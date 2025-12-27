async function getSchedule(today){
    const response = await getRequest(
        `http://${sever}/api/clients/account/calendar/get-schedule/`,
        [['current_date', generateDate(today)], ['email_client', client.email]],
        sessionStorage.getItem('jwt_access'),
    );

    if(response.ok){
        console.log(response);
        allRequiredDataUntouchable=response;
        allRequiredData=structuredClone(response);
        appendSubjectsTeachers(allRequiredData);
        main();
    }else{
        if(typeof response.errorText!='undefined'){
            showMainErrorMessage('Ошибка сервера!');
        }else if(typeof response.hardwareError!='undefined'){
            showMainErrorMessage('Медленное интернет соединение или отказ сервера!');
        }
    }
}