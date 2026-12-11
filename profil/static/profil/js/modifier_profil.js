const inputPhotoProfil = document.querySelector(".form_update_profil_photo");
const photoProfil = document.querySelector(".form_update_profil_photo_profil img");
let urlPhotoSelectionnee;

if (inputPhotoProfil && photoProfil) {
    inputPhotoProfil.addEventListener("change", () => {
        const fichier = inputPhotoProfil.files[0];

        if (!fichier) return;

        if (!fichier.type.startsWith("image/")) {
            inputPhotoProfil.value = "";
            return;
        }

        if (urlPhotoSelectionnee) {
            URL.revokeObjectURL(urlPhotoSelectionnee);
        }

        urlPhotoSelectionnee = URL.createObjectURL(fichier);
        photoProfil.src = urlPhotoSelectionnee;
        photoProfil.alt = `Aperçu de la photo sélectionnée : ${fichier.name}`;
    });

    window.addEventListener("beforeunload", () => {
        if (urlPhotoSelectionnee) {
            URL.revokeObjectURL(urlPhotoSelectionnee);
        }
    });
}
