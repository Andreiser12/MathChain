window.mathChainFilePreview = {
    create: async function (streamReference, contentType) {
        const buffer = await streamReference.arrayBuffer();
        return URL.createObjectURL(new Blob([buffer], { type: contentType }));
    },
    revoke: function (url) {
        if (url) {
            URL.revokeObjectURL(url);
        }
    }
};
