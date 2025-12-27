
async function signin(email, password){
    const header=document.getElementById('header');
    const errorMessage=document.getElementById('errorMessage');

    const val_email=email.value;
    const val_password=password.value;
    
    if(!checkEmail(email)){
        header.innerHTML="Внимание!"
        errorMessage.innerHTML="Наиболее вероятно, такой почты не существует!"
        email.className='error';
    }else if(password.value==''){
        header.innerHTML="Внимание!"
        errorMessage.innerHTML="Вы не ввели пароль!"
        password.className='password error';
    }else{
        const response=await postRequest(
            `http://${sever}/api/clients/authentification/signin/`,
            {
                email: val_email,
                password: val_password,
            },
        );

        if(response.ok){
            sessionStorage.setItem('jwt_access', response.data.token.access);
            sessionStorage.setItem('jwt_refresh', response.data.token.refresh);

            client.email=val_email;
            client.password=val_password;

            location.href="../main/main.html";
        }else{
            if(typeof response.errorText!='undefined'){
                header.innerHTML='Внимание!';
                errorMessage.innerHTML='Ошибка сервера!';
            }else if(typeof response.hardwareError!='undefined'){
                header.innerHTML='Внимание!';
                errorMessage.innerHTML='Медленное интернет соединение или отказ сервера!';
            }
        }
        
    }
}

function errorCleaner(){
    document.getElementById('header').innerHTML='Рады вас видеть!';
    document.getElementById('errorMessage').innerHTML="";
    document.getElementById('email').className='';
    document.getElementById('password').className='password';
}