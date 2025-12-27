async function getPersonalInfo(email_client, user_name, user_profile_name, user_profile_surname){
    const response = await getRequest(
        `http://${sever}/api/clients/account/get/personal-info/`,
        [['email_client', email_client]],
        sessionStorage.getItem('jwt_access'),
    );

    if(response.ok){
        
        client.name=response.data.first_name;
        client.surname=response.data.last_name;

        user_name.innerHTML=client.name;
        user_profile_name.value=client.name;
        user_profile_surname.value=client.surname;



    }else{
        if(typeof response.hardwareError!='undefined'){
            showMainErrorMessage("Ошибка сервера!");
        }else if(typeof response.errorText!='undefined'){
            showMainErrorMessage("Медленное интернет соединение или отказ сервера!");
        }
        client.name=null;
        client.surname=null;
    }
}