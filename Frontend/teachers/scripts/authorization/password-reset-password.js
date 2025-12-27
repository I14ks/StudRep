async function passwordResetPassword(password, confirmation){
    const val_password=password.value;
    const check=checkPassword(password);

    const header=document.getElementById('header');
    const errorMessage=document.getElementById('errorMessage');
    const message=document.getElementById('message');

    if(check=='ok'){
        if(val_password==confirmation.value){
            
            const response = await postRequest(
                `http://${sever}/api/clients/authentification/password-recovery/`,
                {
                    email: client.email,
                    password: val_password,
                    password_confirmation: val_password,
                },
            );
            header.innerHTML="Внимание!";

            if(response.ok){
                message.innerHTML="Ваш пароль был успешно изменён! Вы будете перенаправлены на страницу входа!";
                setTimeout(()=>{location.href='signin.html';}, 3000);
            }else{
                if(typeof response.errorText!='undefined'){
                   errorMessage.innerHTML="Ошибка сервера!"; 
                }else if(typeof response.hardwareError!='undefined'){
                    errorMessage.innerHTML='Медленное интернет соединение или отказ сервера!';
                }
            }
            
        }else{
            errorMessage.innerHTML='Пароли не совпадают!'
            confirmation.className='password error';
        }

    }else{
        header.innerHTML='Внимание!';
        password.className='password error';

        switch(check){
            case 'empty':
                errorMessage.innerHTML='Поле "Пароль" не может быть пустым!';
                break;
            case 'tooShort':
                errorMessage.innerHTML='Длинна пароля должна быть не менее 8 символов!';
                break;
        }



    }
}

function errorCleaner(){
    document.getElementById('header').innerHTML='Восстановление пароля';
    document.getElementById('errorMessage').innerHTML="";

    document.getElementById('password').className='password';
    document.getElementById('passwordConfirmation').className='password';
}