function checkUserDataChanges(first_name, last_name, birth_date, email, phone, password,
                              password_confirmation, password_confirmation_holder, error_message, button){
    let birthDateCheck=checkBirthdate(birth_date.value);
    let passwordCheck=checkPassword(password);
    if(button.innerHTML=="Отлично!"){
        closeUserProfile(document.getElementById('modalBG'),
                         document.getElementById('modal-user-profile'),
                         document.getElementById('send-user-profile-changes'),
                         document.getElementById('password-confirmation-holder'),
                         document.getElementById('first-name'),
                         document.getElementById('last-name'),
                         document.getElementById('birthdate'),
                         document.getElementById('email'),
                         document.getElementById('phone'),
                         document.getElementById('password'),
                         document.getElementById('error-message-user-profile'),
                         document.getElementById('message-user-profile'),
                         document.getElementById('user-avatar'),
                         document.getElementById('user-profile-avatar'),
                        );
    }else if(userDataChangeFlags.personal_info==true && userDataChangeFlags.avatar==true){
        if(personalInfoCheck){
            sendUserDataChanges({
                first_name: first_name.value,
                last_name: last_name.value,
                birthdate: birth_date.value, 
                email: email.value,
                phonenumbers: phone.value,
                password: password.value,
                password_confirmation: password_confirmation.value,
            }, error_message);

            sendUserAvatar(document.getElementById('upload-avatar'), error_message);
        }

    }else if(userDataChangeFlags.personal_info==true){
        if(personalInfoCheck){
            sendUserDataChanges({
                first_name: first_name.value,
                last_name: last_name.value,
                birthdate: birth_date.value, 
                email: email.value,
                phonenumbers: phone.value,
                password: password.value,
                password_confirmation: password_confirmation.value,
            }, error_message);
        }
    }else if(userDataChangeFlags.avatar==true){
        sendUserAvatar(document.getElementById('upload-avatar'), error_message);
    }

    function personalInfoCheck(){
        if(!checkName(first_name.value)){
            first_name.className="error";
            error_message.innerHTML="Недопустимое имя! Можно использовать исключительно буквы русского или английского алфавитов!";
            return false;
        }else if(!checkName(last_name.value)){
            last_name.className="error";
            error_message.innerHTML="Недопустимая фамилия! Можно использовать исключительно буквы русского или английского алфавитов!";
            return false;
        }else if(birthDateCheck!='ok'){
            birth_date.className="error";
            if(birthDateCheck=="empty"){
                error_message.innerHTML="Дата рождения не может быть пустой!";
            }else if(birthDateCheck=="tooLowAge"){
                error_message.innerHTML="Вы слишком молоды для обладания аккаунтом данного ресурса!";
            }else if(birthDateCheck=="tooHighAge"){
                error_message.innerHTML="Пользоваться нашим ресурсом могут исключительно живые люди!";
            } 
            return false;   
        }else if(!checkEmail(email)){
            email.className="error";
            error_message.innerHTML="Вероятно, такой почты не существует!";
            return false;
        }else if(!checkPhoneNumber(phone)){
            phone.className="error";
            error_message.innerHTML="Вероятно, такого телефона не существует или он не является телефоном РФ";
            return false;
        }else if(passwordCheck!="ok"){
            password.className="error";
            if(passwordCheck=="empty"){
                error_message.innerHTML="Пароль не может отсутствовать!";
            }else if(passwordCheck=="tooShort"){
                error_message.innerHTML="Пароль слишком короткий!";
            }
            return false;
        }else if(password.value!=password_confirmation.value && password_confirmation_holder.style.display!='none'){
            password_confirmation.className="error";
            error_message.innerHTML="Пароли не совпадают!";
            return false;
        }

        client.name=first_name.value;
        client.surname=last_name.value;
        client.birthdate=birth_date.value;
        client.email=email.value;
        client.phone=phone.value;
        client.password=password.value;

        return true;
    }

}