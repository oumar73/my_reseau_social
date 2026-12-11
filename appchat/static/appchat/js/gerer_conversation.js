// programme qui permet de supprimer une conversation
let conversation_sauvegarger_temporairement=null;
let id_conversation_toucher=null;
document.addEventListener("contextmenu",(e)=>{
    e.stopPropagation();
    const conversation_toucher=e.target.closest(".conversation");
    if (conversation_toucher){
            e.preventDefault();
            const menu_conversation=document.querySelector(".menu_mes_conversations");
            if(menu_conversation){
            menu_conversation.style.display="flex";
            id_conversation_toucher=conversation_toucher.dataset.id;
            let conversation_est_epingler = conversation_toucher.dataset.epingler;
            const btn_conversation_est_epinlger=document.querySelector(".btn_epingler_conversation");
            if(conversation_est_epingler==="True" && btn_conversation_est_epinlger){    
                if (btn_conversation_est_epinlger){
                    btn_conversation_est_epinlger.textContent="Dépingler";
                }
            }
            else{
                btn_conversation_est_epinlger.textContent="Épingler";
            }
            conversation_sauvegarger_temporairement=conversation_toucher;
            position_menu_conversation(conversation_toucher);
        
        }
        
    }
})
// la fonction qui permet de position le menu d'une conversation selon la position de la conversation
function position_menu_conversation(conversation_toucher){
    const menu_conversation=document.querySelector(".menu_mes_conversations");
    // position du menu dans la conversation
    const mesure_conversation_toucher = conversation_toucher.getBoundingClientRect();
    const mesure_menu_conversation= menu_conversation.getBoundingClientRect();
    let top = mesure_conversation_toucher.bottom;
        // si le menu depasse le bas de l'ecran, on le place au dessus de la conversation
    if(top + mesure_menu_conversation.height>window.innerHeight) {
        top=mesure_conversation_toucher.top-mesure_menu_conversation.height
    }
    menu_conversation.style.top= top + "px";
    menu_conversation.style.left=mesure_conversation_toucher.left + "px";

}
// programme qui maintient intacte le menu de la conversation
window.addEventListener("resize",()=>{
    if(conversation_sauvegarger_temporairement){
        position_menu_conversation(conversation_sauvegarger_temporairement);
    }
})
// programme qui permet de masquer une conversation au click de window
document.addEventListener("click",(e)=>{
    e.stopPropagation();
    const menu_conversation=document.querySelector(".menu_mes_conversations");
    if(menu_conversation){
        menu_conversation.style.display="none";
    }
})

// la fonction qui permet de positionner le block de confirmation d'une conversation
function posistion_div_conversation_btn_oui_supprimer_ou_non(conversation_toucher){
    const div_conversation_btn_oui_supprimer_ou_non=document.querySelector(".div_conversation_btn_oui_supprimer_ou_non");
    // posistion_div_conversation_btn_oui_supprimer_ou_non
    const mesure_conversation_toucher = conversation_sauvegarger_temporairement.getBoundingClientRect();
    const mesure_div_conversation_btn_oui_supprimer_ou_non= div_conversation_btn_oui_supprimer_ou_non.getBoundingClientRect();
    let top = mesure_conversation_toucher.bottom;
        // si le menu depasse le bas de l'ecran, on le place au dessus de la conversation
    if(top + mesure_div_conversation_btn_oui_supprimer_ou_non.height>window.innerHeight) {
        top=mesure_conversation_toucher.top-mesure_div_conversation_btn_oui_supprimer_ou_non.height
    }
    div_conversation_btn_oui_supprimer_ou_non.style.top= top + "px";
    div_conversation_btn_oui_supprimer_ou_non.style.left=mesure_conversation_toucher.left + "px";
}
//programme : le block de confirmation d'une conversation n'apparaît que si l'on appuie sur le bouton supprimer
document.addEventListener("click",(e)=>{
    const btn_supprimer_conversation=e.target.closest(".btn_supprimer_conversation");
    if (btn_supprimer_conversation){
        e.preventDefault();   
        const div_conversation_btn_oui_supprimer_ou_non=document.querySelector(".div_conversation_btn_oui_supprimer_ou_non");
        div_conversation_btn_oui_supprimer_ou_non.style.display="flex";
        posistion_div_conversation_btn_oui_supprimer_ou_non(conversation_sauvegarger_temporairement);
    }
})
// // programme qui maintient intacte le block de confirmation d'une conversation
window.addEventListener("resize",()=>{
    posistion_div_conversation_btn_oui_supprimer_ou_non(conversation_sauvegarger_temporairement);
})
// le block de confirmation d'une conversation disparait au click du bouton non pour annuler la suppression
document.addEventListener("click",(e)=>{
    const conversation_btn_non_supprimer=e.target.closest(".conversation_btn_non_supprimer");
    if(conversation_btn_non_supprimer){
        e.preventDefault();
        const div_conversation_btn_oui_supprimer_ou_non=document.querySelector(".div_conversation_btn_oui_supprimer_ou_non");
        div_conversation_btn_oui_supprimer_ou_non.style.display="none";
    }
})
// suppression réel de la conversation 
document.addEventListener("click",async(e)=>{
    const conversation_btn_oui_supprimer=e.target.closest(".conversation_btn_oui_supprimer");
    if (conversation_btn_oui_supprimer){
        const div_conversation_btn_oui_supprimer_ou_non=document.querySelector(".div_conversation_btn_oui_supprimer_ou_non");
        e.preventDefault();
        try{
            // alert(id_conversation_toucher);
            const response= await fetch(`/messagerie/supprimer_conversation/${id_conversation_toucher}`,{
                method:'POST',
                headers:{
                    "X-CSRFToken":document.querySelector('[name=csrfmiddlewaretoken]').value
                }
            })
            // alert("status :"+response.status)
            const data = await response.json();
            
            if (data.succes){  
                conversation_sauvegarger_temporairement.remove();
                div_conversation_btn_oui_supprimer_ou_non.style.display="none";
            }
            else{
                alert("erreur lors de la suppression de la conversation");
            }
        }catch(error){
            alert("erreur lors du fetch :"+error);
        }
        
        
    }
})
// -------------------
// -------------------
// -------------------
document.addEventListener("click", async(e)=>{
    const btn_epingler_conversation=e.target.closest(".btn_epingler_conversation");
    if(btn_epingler_conversation){
        e.preventDefault();
        const response = await fetch(`/messagerie/epingler_conversation/${id_conversation_toucher}`,{
            method:'POST',
            headers:{
                "X-CSRFToken":document.querySelector('[name=csrfmiddlewaretoken]').value
            }
        })
        const data = await response.json();
        if (data.est_epingler){
            alert("Conversation épingler avec succès ");
        }
        
    }
})
document.addEventListener("click",(e)=>{
    const menu_mes_conversations_btn_voir_profil=e.target.closest(".menu_mes_conversations_btn_voir_profil");
    if (menu_mes_conversations_btn_voir_profil){
        e.preventDefault();
        const conversation_btn_voir_le_profil=document.querySelector(`.conversation_btn_voir_le_profil[data-id="${id_conversation_toucher}"]`);
        if(conversation_btn_voir_le_profil){
            conversation_btn_voir_le_profil.click();
        }
    }
})
