async function getLearningObjectives(){ //subjects which are available to start training
    const response = await getRequest(
        `http://${sever}/api/all/get/lessons/learning-objective/`,
        sessionStorage.getItem('jwt_access'),
    );

    if(response.ok){
        lessons_learningObjective=response.data;
        appendSubjectsIntoChoiceSubjectModal(lessons_learningObjective);
    }else{
        if(typeof response.errorText!='undefined'){
            showMainErrorMessage('Ошибка сервера!');
        }else if(typeof response.hardwareError!='undefined'){
            showMainErrorMessage('Медленное интернет соединение или отказ сервера!');
        }
    }
}