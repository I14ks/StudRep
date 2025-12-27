function errorCleaner(){
    document.getElementById('header').innerHTML='Восстановление пароля';
    document.getElementById('errorMessage').innerHTML="";
    document.getElementById('email').className='';
}

async function passwordResetEmail(email){

    const header=document.getElementById('header');
    const errorMessage=document.getElementById('errorMessage');

    if(checkEmail(email)){
        const response=await postRequest(
            `http://${sever}/api/clients/authentification/password-recovery/send/`,
            {email: email.value},
        );

        if(response.ok){
            client.email=email.value;
            location.href='password-reset-code.html';
        }else if(typeof response.errorText!='undefined'){
            header.innerHTML='Внимание!';
            errorMessage.innerHTML='Ошибка сервера!';
        }else if(typeof response.hardwareError!='undefined'){
            header.innerHTML='Внимание!';
            errorMessage.innerHTML='Медленное интернет соединение или отказ сервера!';
        }
    }else{
        header.innerHTML='Внимание!';
        errorMessage.innerHTML='Вероятно такой почты не существует!';
        email.className='error';
    }
}

