function openChoiceSubjectModal(modalBG, modal){
    modalBG.style.display='flex';
    modal.style.display='block';
}

function closeChoiceSubjectModal(modalBG, modal){
    modalBG.style.display='none';
    modal.style.display='none';
    study_contract.learning_objective=null;
}

function backstepToModalSubjectChoicer(previousWindow, nextWindow){
    previousWindow.style.display='none';
    nextWindow.style.display='block';
    study_contract.learning_objective=null;
    study_contract.lesson=null;     
}