function goToSubjectAimModal(subject_object){
    const subject=subject_object.id.split('-')[2];
    for(let lesson of lessons_learningObjective){
        console.log(lesson);
        if(lesson.lesson==subject){
           study_contract.lesson=subject;
           document.getElementById('modal-subject-choicer').style.display='none';
           document.getElementById('modal-aim-subject-choicer').style.display='block';
           let aimsForHtml='';
           for(let aim of lesson.learning_objective){
                aimsForHtml+=`<div class="pick-subject-aim-modal flex unselectable" id='modal-aims-${aim}' onclick="setAimForRequest('${aim}')">
                                  <p class="modal-subject-name">${englishIntoRussianAims(aim)}</p>
                              </div>`;
           }
           document.getElementById('modal-aim-subject-choicer-h1-helper').innerHTML=subject_object.children[1].innerHTML;
           document.getElementById('subject-aims').innerHTML=aimsForHtml;

        }
    }
}

function setAimForRequest(aim){
    if(study_contract.learning_objective==null){
        study_contract.learning_objective=aim;
    }else if(study_contract.learning_objective==aim){
        study_contract.learning_objective=null;
    }else{
        study_contract.learning_objective=aim;
    }

    const aims=document.getElementById('subject-aims').children;
    for(let element of aims){
        if(element.id.split('-')[2]==aim){
            element.className='picked-subject-aim-modal flex unselectable'
        }else{
            element.className='pick-subject-aim-modal flex unselectable';
        }
    }

    document.getElementById('modal-subject-choicer-error-message').innerHTML='';
}