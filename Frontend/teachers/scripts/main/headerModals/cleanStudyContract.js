function cleanStudyContract(){
    study_contract.lesson=null;
    study_contract.learning_objective=null;

    const aims=document.getElementById('subject-aims').children;

    for(let element of aims){
        element.className='pick-subject-aim-modal flex unselectable';
    }
}