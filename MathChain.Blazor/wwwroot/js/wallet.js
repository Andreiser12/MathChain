window.getMetaMaskProvider = function() {
    if (typeof window.ethereum === "undefined") return null;
    if (window.ethereum.providers && window.ethereum.providers.length > 0) {
        const found = window.ethereum.providers.find(p => p.isMetaMask && !p.isPhantom);
        if (found) return found;
    }
    if (window.ethereum.isMetaMask && !window.ethereum.isPhantom) {
        return window.ethereum;
    }
    return window.ethereum;
};

window.connectMetaMask = async function() {
    try {
        console.log("[MetaMask] Inițiere conectare MetaMask...");
        const provider = window.getMetaMaskProvider();
        if (!provider) {
            alert("MetaMask was not found in this browser. Install the extension and make sure it is enabled.");
            return null;
        }

        try {
            await provider.request({
                method: 'wallet_requestPermissions',
                params: [{ eth_accounts: {} }]
            });
        } catch (e) {
            console.log("[MetaMask] wallet_requestPermissions info:", e);
        }

        const accounts = await provider.request({
            method: 'eth_requestAccounts'
        });

        console.log("[MetaMask] Conturi primite:", accounts);
        if (!accounts || accounts.length === 0) return null;
        window.mathchainProvider = provider;
        return accounts[0];
    } catch (err) {
        console.error("[MetaMask] Eroare connectMetaMask:", err);
        return null;
    }
};

window.connectPhantom = async function() {
    try {
        const evmProvider = window.phantom?.ethereum ||
            (window.ethereum?.isPhantom ? window.ethereum : null) ||
            (window.ethereum?.providers ? window.ethereum.providers.find(p => p.isPhantom) : null);

        if (!evmProvider) {
            alert("Phantom was not found or its Ethereum support is disabled. Install Phantom and enable Ethereum in its settings.");
            return null;
        }

        const accounts = await evmProvider.request({ method: 'eth_requestAccounts' });
        if (!accounts || accounts.length === 0) return null;

        window.mathchainProvider = evmProvider;
        return accounts[0];
    } catch (err) {
        console.error("[Phantom] connect failed:", err);
        return null;
    }
};

window.mathchainProvider = null;

window.getWalletChainId = async function() {
    const provider = window.mathchainProvider;
    if (!provider) {
        throw new Error("No wallet is connected.");
    }

    const chainIdHex = await provider.request({ method: 'eth_chainId' });
    return parseInt(chainIdHex, 16);
};

window.signLoginMessage = async function(address, message) {
    const provider = window.mathchainProvider;
    if (!provider) {
        throw new Error("No wallet is connected.");
    }

    const bytes = new TextEncoder().encode(message);
    const hexMessage = "0x" + Array.from(bytes, b => b.toString(16).padStart(2, "0")).join("");

    return await provider.request({
        method: 'personal_sign',
        params: [hexMessage, address]
    });
};

window.sendWalletTransaction = async function(network, to, data, valueHex) {
    const provider = window.mathchainProvider || window.getMetaMaskProvider();
    if (!provider) {
        throw new Error("No wallet extension was found.");
    }

    const accounts = await provider.request({ method: 'eth_requestAccounts' });
    if (!accounts || accounts.length === 0) {
        throw new Error("No wallet account is connected.");
    }

    await window.switchWalletNetwork(provider, network);

    return await provider.request({
        method: 'eth_sendTransaction',
        params: [{ from: accounts[0], to: to, data: data || '0x', value: valueHex || '0x0' }]
    });
};

window.switchWalletNetwork = async function(provider, network) {
    const chainIdHex = "0x" + Number(network.chainId).toString(16);

    try {
        await provider.request({ method: 'wallet_switchEthereumChain', params: [{ chainId: chainIdHex }] });
    } catch (switchError) {
        const isUnknownChain = switchError.code === 4902 || switchError?.data?.originalError?.code === 4902;
        if (!isUnknownChain) {
            throw switchError;
        }

        await provider.request({
            method: 'wallet_addEthereumChain',
            params: [{
                chainId: chainIdHex,
                chainName: network.networkName,
                rpcUrls: [network.rpcUrl],
                blockExplorerUrls: network.explorerUrl ? [network.explorerUrl] : [],
                nativeCurrency: { name: 'Ether', symbol: 'ETH', decimals: 18 }
            }]
        });
    }
};

window.connectPaymentWallet = async function() {
    const provider = window.mathchainProvider || window.getMetaMaskProvider();
    if (!provider) {
        return null;
    }

    const accounts = await provider.request({ method: 'eth_requestAccounts' });
    if (!accounts || accounts.length === 0) {
        return null;
    }

    window.mathchainPaymentProvider = provider;
    return accounts[0];
};

window.signPaymentAuthorization = async function(network, address, typedData) {
    const provider = window.mathchainPaymentProvider || window.mathchainProvider || window.getMetaMaskProvider();
    if (!provider) {
        throw new Error("No wallet extension was found.");
    }

    await window.switchWalletNetwork(provider, network);

    return await provider.request({
        method: 'eth_signTypedData_v4',
        params: [address, typedData]
    });
};

// Which wallet extensions the browser has, so the login page can say "Detected" or offer the install link.
window.detectWallets = function () {
    const eth = window.ethereum;
    const providers = eth && eth.providers && eth.providers.length ? eth.providers : (eth ? [eth] : []);
    return {
        metaMask: providers.some(p => p && p.isMetaMask && !p.isPhantom),
        phantom: !!(window.phantom && window.phantom.ethereum) || providers.some(p => p && p.isPhantom)
    };
};
