async function getAvatar(email, user_avatar, user_profile_avatar) { 
    const response = await getRequest(
        `http://${sever}/api/clients/account/avatar/get-url/`,
        [['email_client', email]],
        sessionStorage.getItem('jwt_access'),
    );

    if(response.ok){ 
        user_avatar.style.backgroundImage=`url(${response.data.url})`;
        user_profile_avatar.style.backgroundImage=`url(${response.data.url})`;
        client.avatar=response.data;
    }else{
        if(typeof response.errorText!='undefined'){
            showMainErrorMessage('Ошибка сервера!');
        }else if(typeof response.hardwareError!='undefined'){
            showMainErrorMessage('Медленное интернет соединение или отказ сервера!');
        }

    }
}