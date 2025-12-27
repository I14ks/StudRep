function showMainErrorMessage(errorText){
    errorMessage.innerHTML=errorText;
    messageBox.style.display='flex';
}

function hideMainErrorMessage(){
    errorMessage.innerHTML="";
    messageBox.style.display='none';
}

function showModalMessage(text, modalToClose){
    modalToClose.style.display='none';
    document.getElementById('modal-message').style.display='block';
    document.getElementById('modal-message-text').innerHTML=text;
}

function closeModalMessage(backUpModal, cleanFunction){
    if(backUpModal!=null){
        backUpModal.style.display='block';
    }
    document.getElementById('modal-message').style.display='none';
    document.getElementById('modal-message-text').innerHTML='';
    
    if(cleanFunction!=null){
        cleanFunction();
    }
}

function showModalErrorMessage(errorText, modalToClose){
    modalToClose.style.display='none';
    document.getElementById('modal-errorMessage').style.display='block';
    document.getElementById('modal-errorMessage-text').innerHTML=errorText;
}

function closeModalErrorMessage(errorBox, errorText, modalBG){
    errorBox.style.display='none';
    errorText.innerHTML='';
    modalBG.style.display='none';
    study_contract.learning_objective=null;
    const aims=document.getElementById('subject-aims').children;

    for(let element of aims){
        element.className='pick-subject-aim-modal flex unselectable';
    }
}

function hideModalErrorMessage(errorBox, messageText, previousModal){

    const aims=document.getElementById('subject-aims').children;

    errorBox.style.display='none';
    for(let element of aims){
        element.className='pick-subject-aim-modal flex unselectable';
    }
    study_contract.learning_objective=null;

    messageText.innerHTML='';
    previousModal.style.display='block';

}