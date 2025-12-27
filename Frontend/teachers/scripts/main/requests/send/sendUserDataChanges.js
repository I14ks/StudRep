async function sendUserDataChanges(json, error_message){
    const response = await putRequest(
        `http://${sever}/api/clients/authentification/update/all-parameters/`,
        json,
        sessionStorage.getItem('jwt_access'),
    );

    if(response.ok){
        console.log('ok');
        document.getElementById('send-user-profile-changes').innerHTML="Отлично!";
        document.getElementById('message-user-profile').innerHTML="Ваши данные успешно сохранены!";
    }else{
        if(typeof response.hardwareError!="undefined"){
            error_message.innerHTML="Ошибка подключения! Проверьте подключение к интеренету, перезугрузите сайт, если не поможет - обратитесь в поддержку!";
        }else if(typeof response.errorText!="undefined"){
            error_message.innerHTML="Ошибка сервера! У нас что-то сломалось... Обратитесь в поддержку, опишите ситуацию, приложите скриншот, приносим временные извинения за искренние неудобства!";
        }
    }
}