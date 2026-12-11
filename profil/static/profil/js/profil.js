
// l'appuie du bouton s'abonner n'importe où sur la page
document.addEventListener("click", async(e)=>{
    const btn_abonnement=e.target.closest('.btn_abonnement');
    if (!btn_abonnement) return;
    e.preventDefault();
    const csrftoken=document.querySelector('input[name="csrfmiddlewaretoken"]').value;
    const ID_profil=btn_abonnement.dataset.id;
    try{
        const response= await fetch(`/profil/abonnement_view/${ID_profil}/`,{
            method: "POST",
            headers:{
                "X-CSRFToken":csrftoken
            }
        });
        const data= await response.json();
        if( data.est_abonne ){
            btn_abonnement.textContent="Se désabonner";
        }else{
            btn_abonnement.textContent="S'abonner";
        }
    }catch(error){
        alert(error);
    }
})
// programme qui permet de chercher un utilisateur par le nom 
let timeoutRechercher;
document.addEventListener("input",(e)=>{
    const input_rechercher=e.target.closest(".input_rechercher_profil");
    if (input_rechercher){
        const containeur_elements_chercher=document.querySelector(".containeur_elements_chercher");
        if (containeur_elements_chercher){
            // alert("bien selectionné")
            clearTimeout(timeoutRechercher);
            const valeur_input_rechercher=input_rechercher.value.trim();
            // alert("1");
            timeoutRechercher = setTimeout(async()=>{
                try{
                    // alert("1");
                    const response = await fetch(`/profil/rechercher_profil/?q=${encodeURIComponent(valeur_input_rechercher)}`,{
                        headers:{ 'X-Requested-with' : 'XMLHttpRequest' }
                    })
                    const data = await response.json();
                    containeur_elements_chercher.innerHTML=data.html;
                }catch(error){
                    alert("erreur"+error)
                }
                
            },300)
        }
        
    }
})

// alert(window.innerWidth);