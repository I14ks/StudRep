function openUserProfile(modalBG, modal, first_name, last_name, birth_date, email, phone, password, password_confirmation_holder){
    modalBG.style.display='flex';
    modal.style.display='block';

    first_name.value=client.name;
    last_name.value=client.surname;
    birth_date.value=client.birthdate;
    email.value=client.email;
    phone.value=client.phone;
    password.value=client.password;
    

    addEventListener("keyup", phoneEventListenerToRemove);



}

function closeUserProfile(modalBG, modal, button, password_confirmation, first_name,
                          last_name, birth_date, email, phone, password, error_message, message, avatar, profile_avatar){
    modalBG.style.display='none';
    modal.style.display='none';
    button.style.display='none';
    password_confirmation.style.display='none';

    userDataChangeFlags.avatar=false;
    userDataChangeFlags.personal_info=false;

    avatar.style.backgroundImage=`url(${client.avatar})`;
    profile_avatar.style.backgroundImage=`url(${client.avatar})`;

    button.innerHTML="Отправить изменения";

    first_name.className="";
    last_name.className="";
    birth_date.className="";
    email.className="";
    phone.className="";
    password.className="";
    error_message.innerHTML="";
    message.innerHTML="";
    removeEventListener("keyup", phoneEventListenerToRemove);
}

function phoneEventListenerToRemove(event){
    let first_name=document.getElementById('first-name');
    let last_name=document.getElementById('last-name');
    let birth_date=document.getElementById('birthdate');
    let email=document.getElementById('email');
    let phone=document.getElementById('phone');
    let password=document.getElementById('password');
    let password_confirmation_holder=document.getElementById('password-confirmation-holder');

    let button=document.getElementById('send-user-profile-changes');

    if(first_name.value!=client.name||
        last_name.value!=client.surname||
        birth_date.value!=client.birthdate||
        email.value!=client.email||
        phone.value!=client.phone||
        password.value!=client.password){
        button.style.display='block';
        userDataChangeFlags.personal_info=true;
    }else if(userDataChangeFlags.avatar==true){
        button.style.display='block';
    }else{
        button.style.display='none';
    }

    if(password.value!=client.password){
            password_confirmation_holder.style.display='block';
    }else{
        password_confirmation_holder.style.display='none';
    }
}