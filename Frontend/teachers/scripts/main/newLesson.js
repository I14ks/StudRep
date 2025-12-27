const availableLesson={
    input: null,
    function: addColonOrPreventAction,
    lessons_conunter: 1,
    lessons_to_send: [],
    date_for_lessons_to_send: '',
    availableSubjects: [
        {
            lesson: "IT",
            learning_objective:["OGE", "EGE"],
        },
        {
            lesson: "Math",
            learning_objective: ["OGE", "OLI"],
        }
    ],
}
let aimsSubjectsSend;
let subjectsDisabledNewLesson=[];
let aimsDisabledNewLesson=[];
//! should be deleted on close and hide send button as well

function generateAllAvailableLessons(subjectsWeCanTeachHolder){
    aimsSubjectsSend=availableLesson.availableSubjects.slice();
    let html='';
    for(let lesson of availableLesson.availableSubjects){
        html+=`
            <div>
                <h2 onclick="openLessonsAims(this, document.getElementById('lessonAim-${lesson.lesson}-holder'), '${lesson.lesson}')" class="openLessonsAims openLessonsAims-enabled" id="lesson-${lesson.lesson}-newLesson">${englishIntoRussianSubjects(lesson.lesson)}</h2>
                <div id="lessonAim-${lesson.lesson}-holder">
                    
                </div>
            </div>`;
    }
    subjectsWeCanTeachHolder.innerHTML=html;
}


function getNewLessonSubjectsAndAims(){
    //part for getNewLessonSubjectsAndAims after getting needed information


}

function setEventListenerForNewLessonTime(input){
    availableLesson.input=input;

    addEventListener('keydown', availableLesson.function);
}

function addColonOrPreventAction(e){
    if(Number.isInteger(+e.key)){
        if(availableLesson.input.value.length<5){
            if(availableLesson.input.value.length==1){
                if(availableLesson.input.value>2 || availableLesson.input.value==2 && e.key>3){
                    e.preventDefault();
                    availableLesson.input.value="23:";
                }else{
                    e.preventDefault();
                    availableLesson.input.value+=`${e.key}:`;
                }
            }else if(availableLesson.input.value.length==2){
                availableLesson.input.value+=':';
            }else if(availableLesson.input.value.length==4){
                e.preventDefault();
                if(availableLesson.input.value.slice(3,4)>5){
                    availableLesson.input.value=availableLesson.input.value.slice(0,3)+"59";
                }else{
                    availableLesson.input.value+=e.key;
                }
                availableLesson.inputready=true;
            }
        }else{
            e.preventDefault();
        }
    }else if(e.key=="Backspace"){
        if(availableLesson.input===document.activeElement){
            if(availableLesson.input.value.length==4){
                e.preventDefault();
                availableLesson.input.value=availableLesson.input.value.slice(0,2);
            }
        }
    }else if(e.key=="Enter" && availableLesson.input.value.length==5){
            addNewLesson(availableLesson.input, document.getElementById("newLesson-div-holder"), document.getElementById('send-newLesson-button'));
    }else{ 
        e.preventDefault();       
    }

}  

function addNewLesson(input, div_holder, button){
    let preHTML='';
    
    if(aimsSubjectsSend.length!=0){
        for(let aimSubject of aimsSubjectsSend){
            let partlyCheck=false;
            for(let isPartly of aimsDisabledNewLesson){
                for(let startInfoLesson of availableLesson.availableSubjects){
                    if(aimSubject.lesson==isPartly.lesson && startInfoLesson.lesson==isPartly.lesson &&
                        startInfoLesson.learning_objective.length != isPartly.aims.length){
                        partlyCheck=true;
                    }
                }
            }
            if(partlyCheck){
                preHTML+=`<img src="../images/main/subjects/${aimSubject.lesson}Partly.svg" class="newLesson-subject-img" alt="">`;
            }else{
                preHTML+=`<img src="../images/main/subjects/${aimSubject.lesson}.svg" class="newLesson-subject-img" alt="">`;
            }
        }
        if(input.value.length==5){
            div_holder.innerHTML+=`<div class="newLesson-div flex" id="newLesson_${availableLesson.input.value}">
                                    <div class="newLesson-div-1">Начало: ${input.value}</div>
                                    <div class="newLesson-div-2">
                                        ${preHTML}
                                    </div>
                                    <div class="newLesson-div-3">
                                        <img src="../images/main/cross.svg" alt="" class="newLesson-cross" 
                                        onclick="deleteNewLessonBeforeSave(document.getElementById('newLesson_${availableLesson.input.value}'),
                                        document.getElementById('newLesson-div-holder'),
                                        document.getElementById('send-newLesson-button'))">
                                    </div>
                                  </div>`;
            availableLesson.lessons_to_send.push([input.value, structuredClone(aimsSubjectsSend)]);
            availableLesson.input.value="";
            availableLesson.input.focus();
            button.style.display="block";
        }

    }else{
        document.getElementById("newLesson-errorMessage-noLessonsChosen").style.display='block';
    }

    // div_holder.scrollTop = div_holder.scrollHeight; for sharp one
     div_holder.scrollTo({
      top: div_holder.scrollHeight,
      behavior: 'smooth'
    });

}

function deleteNewLessonBeforeSave(divToDelete, newLessons_holder, button){
    divToDelete.remove();
    for(let index in availableLesson.lessons_to_send){
        if(divToDelete.id.split('_')[1]==availableLesson.lessons_to_send[index][0]){
            availableLesson.lessons_to_send.splice(index, 1);
        }
    }
    if(newLessons_holder.innerHTML==""){
        button.style.display="none";
    }
}

async function sendNewLesson(div_holder){
    console.log(availableLesson.lessons_to_send);
    //send to the server
    const isNewLessonSended=await postRequest(
        `http://${sever}/api/teachers/account/calendar/create-data/`,
        availableLesson.lessons_to_send,
        sessionStorage.getItem('jwt_access'),
    );
    availableLesson.lessons_to_send=[];
    div_holder.innerHTML='';
    availableLesson.date_for_lessons_to_send='';

}

function openLessonsAims(h2, aim_holder, lesson){
    document.getElementById("newLesson-errorMessage-noLessonsChosen").style.display='none';

    let html='';
    if(h2.className=='openLessonsAims openLessonsAims-enabled'){
        h2.className='openLessonsAims openLessonsAims-disabled';
        for(let index=0; aimsSubjectsSend.length>index; index++){
            if(aimsSubjectsSend[index].lesson==lesson){
                const disabled=aimsSubjectsSend.splice(index,1)[0];
                subjectsDisabledNewLesson.push(disabled.lesson);
                subjectsDisabledNewLesson=[...new Set(subjectsDisabledNewLesson)];
                subjectsDisabledNewLesson=Array.from(subjectsDisabledNewLesson);
                break;
            }
            
        }
    }else if(h2.className=='openLessonsAims openLessonsAims-disabled'){
        h2.className='openLessonsAims openLessonsAims-partlyEnabled';
        for(let index1=0; availableLesson.availableSubjects.length>index1; index1++){
            if(lesson==availableLesson.availableSubjects[index1].lesson){
                for(let index2=0; availableLesson.availableSubjects[index1].learning_objective.length>index2; index2++){
                    let checkLessonFlag=false;
                    for(let checkLesson of aimsDisabledNewLesson){
                        if(checkLesson.lesson==lesson){
                            checkLessonFlag=true;
                        }
                    }

                    if(!checkLessonFlag){                    
                        aimsDisabledNewLesson.push({lesson: lesson, aims: availableLesson.availableSubjects[index1].learning_objective.slice()});
                    }
                }
            }
        }
        for(let lessonObject of availableLesson.availableSubjects){
            if(lesson==lessonObject.lesson){
                for(let objective of lessonObject.learning_objective){
                    html+=`
                    <p class="lessonAim" onclick="crossOutAim(this, '${lesson}', '${objective}', document.getElementById('lessonAim-${lesson}-holder'), document.getElementById('lesson-${lesson}-newLesson'),
                    document.getElementById('${aim_holder.id}'))">${englishIntoRussianAims(objective)}</p>`;
                }
            }
        }
        for(let index=0; subjectsDisabledNewLesson.length>index; index++){
            if(subjectsDisabledNewLesson[index]==lesson){
                subjectsDisabledNewLesson.splice(index, 1);
            }
        }
        for(let addLesson of availableLesson.availableSubjects){
            if(addLesson.lesson==lesson){
                aimsSubjectsSend.push({lesson: lesson, learning_objective: addLesson.learning_objective.slice()});
            }
        }

    }else if(h2.className=='openLessonsAims openLessonsAims-partlyEnabled'){
        for(let index=0; aimsDisabledNewLesson.length>index; index++){
            if(aimsDisabledNewLesson[index].lesson==lesson){
                aimsDisabledNewLesson.splice(index, 1);
            }
        }
        
        h2.className='openLessonsAims openLessonsAims-enabled';

    }
    for(let indexD=0; subjectsDisabledNewLesson.length>indexD; indexD++){
        for(let indexE=0; aimsSubjectsSend.length>indexE; indexE++){
            if(subjectsDisabledNewLesson[indexD]==aimsSubjectsSend[indexE].lesson){
                aimsSubjectsSend.splice(indexE,1);
            }
        }
    }
    aim_holder.innerHTML=html;
}

function crossOutAim(aimHTML, subject, aim, aimsHolder, h2Lesson, holder){
    if(aimHTML.className=="lessonAim"){
        aimHTML.className='lessonAim-crossedOut';
        for(let lesson of aimsDisabledNewLesson){
            for(let index=0; lesson.aims.length>index; index++){
                if(lesson.aims[index]==aim && subject==lesson.lesson){
                    lesson.aims.splice(index, 1);
                    for(let indexS=0; aimsSubjectsSend.length>indexS; indexS++){
                        if(aimsSubjectsSend[indexS].lesson==subject){
                            aimsSubjectsSend.splice(indexS, 1);
                            aimsSubjectsSend.push(lesson);
                        }
                    }
                    break;
                }
            }
        }
    }else{
        aimHTML.className='lessonAim';
        for(let lesson of aimsDisabledNewLesson){
            if(lesson.lesson==subject){
                lesson.aims.push(aim);
                break;
            }
        }
    }
    
    let allAimCrossedOut=true;

    for(let i=0; i<aimsHolder.children.length; i++){
        if(aimsHolder.children[i].className=="lessonAim"){
            allAimCrossedOut=false;
            break;
        }
    }
    if(allAimCrossedOut){
        h2Lesson.className='openLessonsAims openLessonsAims-disabled';
        holder.innerHTML="";
        for(let index=0; aimsDisabledNewLesson.length>index; index++){
            if(aimsDisabledNewLesson[index].lesson==subject){
                for(let example of availableLesson.availableSubjects){
                    if(subject==example.lesson){
                        aimsDisabledNewLesson.splice(index, 1);
                        for(let indexS=0; aimsSubjectsSend.length>indexS; indexS++){
                            if(aimsSubjectsSend[indexS].lesson==subject){
                                aimsSubjectsSend.splice(indexS, 1);
                                break;
                            }
                        }

                    }
                }
            }
        }
    }

}