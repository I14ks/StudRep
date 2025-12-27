async function passwordResetCode(code){
    const header=document.getElementById('header');
    const errorMessage=document.getElementById('errorMessage');
    const val_code=code.value;

    if(val_code.length<7|| val_code.length>7){
        header.innerHTML='Внимание!';
        errorMessage.innerHTML='Код должен содержать семь символов!';
        code.className='error';
    }else{
      const response= await postRequest(
        `http://${sever}/api/clients/authentification/email-confirmation/`,
        {email: client.email, code: val_code,},
      );

      if(response.ok){
        document.getElementById('message').innerHTML="Подтверждение прошло успешно! Учётная запись создана! Вы будете перенаправлены на страницу входа!";
        setTimeout(()=>{location.href='signin.html';}, 3000);
      }else{
        if(typeof response.errorText!='undefined'){
            header.innerHTML='Внимание!';
            errorMessage.innerHTML='Неверный код или e-mail!';
        }else if(typeof response.hardwareError!='undefined'){
            header.innerHTML='Внимание!';
            errorMessage.innerHTML='Код не был отправлен на проверку! Медленное интернет соединение или отказ сервера!';
        }
      }

    }
}

function resendTimer(timer){
    let time=20;
    timer.innerHTML=`Отправить код повторно через ${time} сек`
    const interval=setInterval(function(){
        if(time==0){
            clearInterval(interval);
            timer.innerHTML='Отправить код повторно';
        }else{
            time--;
            timer.innerHTML=`Отправить код повторно через ${time} сек`;
        }
    }, 1000);
}

async function resendCode(resend){
    const header=document.getElementById('header');
    const errorMessage=document.getElementById('errorMessage');

    if(resend.innerHTML=='Отправить код повторно'){
        resendTimer(resend);
        const response=await postRequest(
            `http://${sever}/api/clients/authentification/email-confirmation/send/`,
            {email: client.email,},
        );

        if(response.ok){
            const code=document.getElementById('code');
            code.placeholder='Запрос кода отправлен';
            setTimeout(()=>{code.placeholder='CODE';}, 3000);
        }else if(typeof response.errorText!='undefined'){
            header.innerHTML='Внимание!';
            errorMessage.innerHTML='Ошибка сервера!';
        }else if(typeof response.hardwareError!='undefined'){
            header.innerHTML='Внимание!';
            errorMessage.innerHTML='Запрос на отправку кода не был отправлен! Медленное интернет соединение или отказ сервера!';
        }
    }
}

function errorCleaner(){
    document.getElementById('header').innerHTML='Подтверждение';
    document.getElementById('errorMessage').innerHTML="";
    document.getElementById('code').className='';
}