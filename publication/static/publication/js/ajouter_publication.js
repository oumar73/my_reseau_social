


const div_appercu_image_choisi=document.querySelector(".div_appercu_image_choisi");
const Input_image=document.querySelector(".Input_image");
const image_choisi=document.querySelector(".image_choisi");
const choisissez_image= document.querySelector(".choisissez_image");
div_appercu_image_choisi.addEventListener("click",()=>{
    Input_image.click();
})
Input_image.addEventListener("change",()=>{
    const fichier_image=Input_image.files[0];
    if(fichier_image){
        const lecteur_image= new FileReader();
        lecteur_image.onload= (e)=>{
            image_choisi.src=e.target.result;
            image_choisi.style.display="block";
            choisissez_image.style.display="none";
        };
        lecteur_image.readAsDataURL(fichier_image);
    }
    
})