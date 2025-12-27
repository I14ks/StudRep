async function sendUserAvatar(input, error_message){

    const formData = new FormData();
    formData.append('file', input.files[0]);
    formData.append('email_client', client.email);
    const response = await postImageRequest(
        `http://${sever}/api/clients/account/avatar/loading/`,
        formData,
        // sessionStorage.getItem('jwt_access'),
    );

    let url=new FileReader();

    url.onloadend=function(){
        client.avatar=url.result;
    }

    url.readAsDataURL(input.files[0]);

    if(response.ok){
        document.getElementById('send-user-profile-changes').innerHTML="Отлично!";
        document.getElementById('message-user-profile').innerHTML="Ваши данные успешно сохранены!"; 
    }else{
        if(typeof response.hardwareError!='undefined'){
            error_message.innerHTML="Ошибка подключения! Проверьте подключение к интеренету, перезугрузите сайт, если не поможет - обратитесь в поддержку!";
        }else if(typeof response.errorText!='undefined'){
            error_message.innerHTML="Ошибка сервера! У нас что-то сломалось... Обратитесь в поддержку, опишите ситуацию, приложите скриншот, приносим временные извинения за искренние неудобства!";
        }
    }
}