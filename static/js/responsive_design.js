
document.addEventListener("click",(e)=>{
    const btn_respnsive=e.target.closest(".btn_responsive");
    if (btn_respnsive){
        const responsive_side_barre_principale=document.querySelector(".side_barre_principale");
        const responsive_page_droite_echange_principale=document.querySelector(".page_droite_echange_principale");
        if(responsive_side_barre_principale && responsive_page_droite_echange_principale){
            if(responsive_side_barre_principale.style.display ==="none" || responsive_side_barre_principale.style.display ===""){
                responsive_side_barre_principale.style.display="grid";
                requestAnimationFrame(()=>{
                    responsive_side_barre_principale.style.width="83%";
                    responsive_page_droite_echange_principale.style.width="17%";
                });
                responsive_page_droite_echange_principale.style.pointerEvents="none";
                // responsive_page_droite_echange_principale.style.opacity="0.1";
                // btn_respnsive.innerHTML="❌";
            }
            else{
                // responsive_side_barre_principale.style.display="none";
                responsive_side_barre_principale.style.width="0";
                responsive_page_droite_echange_principale.style.width="100%";
                responsive_page_droite_echange_principale.style.pointerEvents="auto";
                // responsive_page_droite_echange_principale.style.opacity="1";
                // btn_respnsive.innerHTML="&#9776";
                setTimeout(()=>{
                    responsive_side_barre_principale.style.display="none";
                },100)
            }
                    
        }
    }
})
