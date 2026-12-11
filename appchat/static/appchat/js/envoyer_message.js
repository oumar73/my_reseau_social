
const section_des_messages=document.querySelector(".section_des_messages");
section_des_messages.scrollTop=section_des_messages.scrollHeight;

const form_pour_envoyer_message=document.querySelector(".form_pour_envoyer_message");
const form_btn_envoyer_le_message=document.querySelector(".form_btn_envoyer_le_message");
form_btn_envoyer_le_message.addEventListener("submit",(e)=>{
    e.preventDefault();
})       
if(form_pour_envoyer_message){
    form_pour_envoyer_message.addEventListener("submit", async(e)=>{
        e.preventDefault();
        const formdata= new FormData(form_pour_envoyer_message);
        const texte_message=formdata.get('texte_message');
        if(!texte_message) return;        
        try{
            const response=await fetch(form_pour_envoyer_message.action, {
                method:'POST',
                headers:{
                    'x-Requested-with':'fetch'
                },
                body:formdata
            });
            const data = await response.json();
            const div_temporaire=document.createElement('div');
            div_temporaire.innerHTML=data.html;
            const nouveau_message=div_temporaire.firstElementChild
            section_des_messages.appendChild(nouveau_message);
            form_pour_envoyer_message.reset();
            section_des_messages.scrollTop=section_des_messages.scrollHeight;
        }catch(error){
            alert("erreur lors de l'enoi du message...");
            alert("erreur :"+error);
        }
    })
}