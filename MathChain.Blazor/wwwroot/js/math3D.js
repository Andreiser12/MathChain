// MathChain formula viewer.
// Faithful to the Blender materials in mate.blend: sRGB output, a light Blender-like tone mapping,
// a bright, even environment like the studio light of Blender's Material Preview (metallic letters such as the
// green "arctan" take their colour from it; the black digits are black metal and stay black),
// materials kept exactly as exported, and KHR_materials_emissive_strength applied by hand (three r138 ignores it).
// No bloom: the stage is the grey of Blender's viewport (.mc-stage in app.css) and the emissive signs read
// bright through their emission strength alone, as in Blender's Material Preview.
(function () {
    const instances = {};
    const thumbCache = {};
    let thumbRenderer = null;
    let thumbQueue = Promise.resolve();
    const loader = new THREE.GLTFLoader();
    // Full Blender strength for emission, so the integral sign, "e" and infinity turn light and bright the way
    // Filmic shows them; capped only so nothing clips to plain white.
    const EMISSIVE_CAP = 1.6;
    // The green of the trigonometric functions (material "green", metallic) looks dark on the light-blue stage.
    // A faint green self-light brightens it without changing its hue. Raise the intensity for a lighter green.
    const TRIG_GREEN = 0x2BFF3A;
    const TRIG_GREEN_INTENSITY = 0.35;

    // Like Blender's view transform on these colours: only very bright colours (the emissive integral sign,
    // "e", infinity) move toward white, as Filmic does, so the cyan reads light; everything else keeps its hue
    // and saturation (ACES turned the blue "e" purple and the integral white).
    THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace(
        "vec3 CustomToneMapping( vec3 color ) { return color; }",
        `vec3 CustomToneMapping( vec3 color ) {
            color *= toneMappingExposure;
            float l = dot( color, vec3( 0.2126, 0.7152, 0.0722 ) );
            float m = max( max( color.r, color.g ), color.b );
            color = mix( color, vec3( l ), 0.15 * smoothstep( 0.8, 2.0, m ) );
            return clamp( color, 0.0, 1.0 );
        }`);

    function configureRenderer(renderer) {
        renderer.outputEncoding = THREE.sRGBEncoding;
        renderer.toneMapping = THREE.CustomToneMapping;
        renderer.toneMappingExposure = 1.0;
        renderer.physicallyCorrectLights = true;
    }

    function buildScene(renderer) {
        const scene = new THREE.Scene();
        const world = new THREE.Scene();
        // Mid-grey studio environment: the metallic greens reflect it at Blender's brightness.
        world.background = new THREE.Color(0.55, 0.55, 0.55);
        const pmrem = new THREE.PMREMGenerator(renderer);
        scene.environment = pmrem.fromScene(world, 0).texture;
        pmrem.dispose();

        // A key light in front of the formula left a bright specular spot in the middle of the flat letter faces.
        // The colours are lit by sky/ground and ambient light plus two steep lights above and below, whose
        // reflection on a face that looks at the camera stays wide and soft instead of forming a spot.
        scene.add(new THREE.HemisphereLight(0xffffff, 0x808080, 0.6));
        scene.add(new THREE.AmbientLight(0xffffff, 0.45));
        const top = new THREE.DirectionalLight(0xffffff, 1.1);
        top.position.set(0, 2.0, 0.6);
        scene.add(top);
        const bottom = new THREE.DirectionalLight(0xffffff, 0.5);
        bottom.position.set(0, -2.0, 0.6);
        scene.add(bottom);
        return scene;
    }

    function applyEmissiveStrength(gltf) {
        const defs = (gltf.parser && gltf.parser.json && gltf.parser.json.materials) || [];
        gltf.scene.traverse(node => {
            if (!node.isMesh) return;
            const mats = Array.isArray(node.material) ? node.material : [node.material];
            mats.forEach(mat => {
                const def = defs.find(d => d.name === mat.name);
                const ext = def && def.extensions && def.extensions.KHR_materials_emissive_strength;
                if (ext) mat.emissiveIntensity = Math.min(ext.emissiveStrength / 3, EMISSIVE_CAP);

                if (/^green/i.test(mat.name || "") && mat.emissive) {
                    mat.emissive.setHex(TRIG_GREEN);
                    mat.emissiveIntensity = TRIG_GREEN_INTENSITY;
                }

                // The integral sign is a glowing glass in Blender (transmission 1, IOR 9, white sheen). Against the
                // dark .blend world it reads as bright blue; on the light stage three.js draws the glass almost
                // invisible. Render it as a solid surface so its blue emission is what you see.
                if (mat.transmission > 0) {
                    mat.transmission = 0;
                    mat.ior = 1.5;
                    if ("sheen" in mat) mat.sheen = 0;
                    if ("clearcoat" in mat) mat.clearcoat = 0;
                    mat.needsUpdate = true;
                }
            });
        });
    }

    // Puts the model in a pivot centred on the model, turns it slightly so the depth reads, then fits it:
    // the eight corners of the model's own (unturned) box are projected and the pivot is rescaled and
    // recentred until the formula fills `margin` of the view. Returns a refit function for resizes.
    function placeModel(scene, camera, model, margin, yaw, pitch) {
        model.rotation.x = Math.PI / 2;
        model.updateMatrixWorld(true);
        const center = new THREE.Box3().setFromObject(model).getCenter(new THREE.Vector3());
        model.position.sub(center);
        model.updateMatrixWorld(true);
        const local = new THREE.Box3().setFromObject(model);

        const pivot = new THREE.Group();
        pivot.add(model);
        scene.add(pivot);
        pivot.rotation.y = yaw;
        pivot.rotation.x = pitch;

        const corners = [];
        for (const cx of [local.min.x, local.max.x])
            for (const cy of [local.min.y, local.max.y])
                for (const cz of [local.min.z, local.max.z])
                    corners.push(new THREE.Vector3(cx, cy, cz));

        const size = local.getSize(new THREE.Vector3());

        function fit() {
            camera.updateMatrixWorld(true);
            pivot.position.set(0, 0, 0);
            pivot.scale.setScalar(1 / Math.max(size.x, size.y, 1e-6));
            const vH = 2 * Math.tan(camera.fov * Math.PI / 360) * camera.position.z;
            const vW = vH * camera.aspect;

            for (let i = 0; i < 6; i++) {
                pivot.updateMatrixWorld(true);
                let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
                for (const c of corners) {
                    const p = c.clone().applyMatrix4(pivot.matrixWorld).project(camera);
                    x0 = Math.min(x0, p.x); x1 = Math.max(x1, p.x);
                    y0 = Math.min(y0, p.y); y1 = Math.max(y1, p.y);
                }
                const k = margin / Math.max((x1 - x0) / 2, (y1 - y0) / 2, 1e-6);
                pivot.position.x -= (x0 + x1) / 2 * vW / 2;
                pivot.position.y -= (y0 + y1) / 2 * vH / 2;
                pivot.scale.multiplyScalar(k);
                pivot.position.multiplyScalar(k);
            }
            pivot.updateMatrixWorld(true);
        }

        fit();
        return fit;
    }

    function disposeScene(scene) {
        scene.traverse(node => {
            if (node.geometry) node.geometry.dispose();
            if (node.material) {
                const mats = Array.isArray(node.material) ? node.material : [node.material];
                mats.forEach(m => {
                    Object.keys(m).forEach(k => { if (m[k] && m[k].isTexture) m[k].dispose(); });
                    m.dispose();
                });
            }
        });
        if (scene.environment) scene.environment.dispose();
    }

    function setStatus(canvas, text) {
        const host = canvas.parentElement;
        if (!host) return;
        let msg = host.querySelector(".mc-stage-msg");
        if (!text) { if (msg) msg.remove(); return; }
        if (!msg) { msg = document.createElement("div"); msg.className = "mc-stage-msg"; host.appendChild(msg); }
        msg.textContent = text;
    }

    // Interactive viewer on an existing <canvas>. Drag to orbit, scroll to zoom.
    function loadModel(canvasId, modelPath) {
        if (instances[canvasId]) return;
        const canvas = document.getElementById(canvasId);
        if (!canvas || !modelPath) return;

        const host = canvas.parentElement;
        const width = Math.max(host.clientWidth, 1);
        const height = Math.max(host.clientHeight, 1);

        const renderer = new THREE.WebGLRenderer({ canvas: canvas, alpha: true, antialias: true });
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
        renderer.setSize(width, height);
        configureRenderer(renderer);

        const scene = buildScene(renderer);
        const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 100);
        camera.position.z = 1.5;

        const controls = new THREE.OrbitControls(camera, canvas);
        controls.enableZoom = true;
        controls.enablePan = false;
        controls.enableDamping = true;
        controls.dampingFactor = 0.08;

        const instance = { renderer, scene, camera, controls, animationId: 0, disposed: false, observer: null };
        instances[canvasId] = instance;
        setStatus(canvas, "Loading model…");

        loader.load(modelPath, gltf => {
            if (instance.disposed) { disposeScene(gltf.scene); return; }
            applyEmissiveStrength(gltf);
            instance.refit = placeModel(scene, camera, gltf.scene, 0.8, 0, 0);
            setStatus(canvas, null);
            canvas.dataset.ready = "1";
        }, undefined, error => {
            console.error("Error loading the .glb file:", error);
            if (!instance.disposed) setStatus(canvas, "The 3D model could not be loaded.");
        });

        if (window.ResizeObserver) {
            instance.observer = new ResizeObserver(() => {
                const w = Math.max(host.clientWidth, 1), h = Math.max(host.clientHeight, 1);
                renderer.setSize(w, h);
                camera.aspect = w / h;
                camera.updateProjectionMatrix();
                if (instance.refit) instance.refit();
            });
            instance.observer.observe(host);
        }

        const animate = () => {
            if (instance.disposed) return;
            // keep the current frame id on the instance, so stopModel cancels the live loop
            instance.animationId = requestAnimationFrame(animate);
            controls.update();
            renderer.render(scene, camera);
        };
        animate();
    }

    function stopModel(canvasId) {
        const instance = instances[canvasId];
        if (!instance) return;
        instance.disposed = true;
        cancelAnimationFrame(instance.animationId);
        if (instance.observer) instance.observer.disconnect();
        instance.controls.dispose();
        disposeScene(instance.scene);
        instance.renderer.dispose();
        delete instances[canvasId];
    }

    // Still preview for formula tiles. One shared offscreen renderer draws each model once and the
    // result is cached as an image, so a grid of 30 tiles does not open 30 WebGL contexts.
    function renderThumbnail(modelPath, width, height) {
        const cacheKey = modelPath + "|" + width + "x" + height;
        if (thumbCache[cacheKey]) return thumbCache[cacheKey];

        const job = thumbQueue.then(() => new Promise(resolve => {
            if (!thumbRenderer) {
                thumbRenderer = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true });
                configureRenderer(thumbRenderer);
            }
            thumbRenderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
            thumbRenderer.setSize(width, height, false);

            loader.load(modelPath, gltf => {
                const scene = buildScene(thumbRenderer);
                const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 100);
                camera.position.z = 1.5;
                applyEmissiveStrength(gltf);
                placeModel(scene, camera, gltf.scene, 0.82, 0, 0);
                thumbRenderer.clear();
                thumbRenderer.render(scene, camera);
                const url = thumbRenderer.domElement.toDataURL("image/png");
                disposeScene(scene);
                resolve(url);
            }, undefined, error => {
                console.error("Error loading the .glb file:", error);
                resolve(null);
            });
        }));

        thumbQueue = job.catch(() => null);
        thumbCache[cacheKey] = job;
        return job;
    }

    // Fills every <img data-model="..."> under `rootSelector` that has no preview yet.
    async function renderThumbnails(rootSelector) {
        const root = rootSelector ? document.querySelector(rootSelector) : document;
        if (!root) return;
        // Blazor reuses <img> elements when the page shows another chapter, so an image counts as done only
        // if the model it was drawn from is the one it asks for now.
        const images = Array.from(root.querySelectorAll("img[data-model]"))
            .filter(img => img.dataset.drawn !== img.getAttribute("data-model") && img.getAttribute("data-ready") !== "pending");
        let rerun = false;
        for (const img of images) {
            const path = img.getAttribute("data-model");
            if (!path) continue;
            img.removeAttribute("src");
            img.setAttribute("data-ready", "pending");
            const box = img.parentElement.getBoundingClientRect();
            const w = Math.max(Math.round(box.width) || 320, 64);
            const h = Math.max(Math.round(box.height) || 180, 64);
            const url = await renderThumbnail(path, w, h);
            if (img.getAttribute("data-model") !== path) {
                // The page moved on while this one was drawing: draw what the image asks for now.
                img.removeAttribute("data-ready");
                rerun = true;
                continue;
            }
            img.dataset.drawn = path;
            if (url) {
                img.src = url;
                img.setAttribute("data-ready", "1");
            } else {
                img.setAttribute("data-ready", "error");
            }
        }
        if (rerun) await renderThumbnails(rootSelector);
    }

    function setAutoRotate(canvasId, on) {
        const instance = instances[canvasId];
        if (!instance) return;
        instance.controls.autoRotate = !!on;
        instance.controls.autoRotateSpeed = 1.6;
    }

    // Back to the view the model opened with (OrbitControls saved it when it was created).
    function resetView(canvasId) {
        const instance = instances[canvasId];
        if (!instance) return;
        instance.controls.reset();
    }

    function toggleFullscreen(elementId) {
        const el = document.getElementById(elementId);
        if (!el) return false;
        if (document.fullscreenElement) {
            document.exitFullscreen();
            return false;
        }
        if (el.requestFullscreen) {
            el.requestFullscreen();
            return true;
        }
        return false;
    }

    window.math3D = { loadModel, stopModel, renderThumbnails, setAutoRotate, resetView, toggleFullscreen };
    window.math3D_instances = instances;
})();
