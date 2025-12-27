async function sendStudyContract(study_contract){

    for(let field in study_contract){
        if(study_contract[field]==null){
            document.getElementById('modal-subject-choicer-error-message').innerHTML='Необходимо выбрать цель!';
            return;
        }
    }
    console.log(study_contract);
    const response = await postRequest(
        `http://${sever}/api/clients/account/link/study-contract/`,
        study_contract,
        sessionStorage.getItem('jwt_access'),
    );

    if(response.ok){
        showModalMessage(`Вы записались на подготовку к: ${englishIntoRussianAims(study_contract.learning_objective)} \n C целью: ${englishIntoRussianSubjects(study_contract.lesson)}`,
                         document.getElementById('modal-aim-subject-choicer'));
    }else{
        if(typeof response.errorText!='undefined'){
            showModalErrorMessage('Ошибка сервера!', document.getElementById('modal-aim-subject-choicer'));
        }else if(typeof response.hardwareError!='undefined'){
            showModalErrorMessage('Медленное интернет соединение или отказ сервера!', document.getElementById('modal-aim-subject-choicer'));
        }
    }
    
}