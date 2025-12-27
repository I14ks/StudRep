function isolateSubject(tr){
    console.log(subjectsModalPicked);
    console.log(allRequiredData);
    const subject=tr.id.split('-')[2];
    if(subject=='allSubjects'){
        clearAllSubjectsChosen(subjectsModalPicked);
        document.getElementById('modal-tr-allSubjects').className='modal-picked-tr';
        allRequiredData=structuredClone(allRequiredDataUntouchable);
    }else{
            for(let position in subjectsModalPicked){
                if(subjectsModalPicked[position][0]==subject){
                    if(subjectsModalPicked[position][2]==false){
                        subjectsModalPicked[position][2]=true;
                        tr.className='modal-picked-tr';
                    }else{
                        subjectsModalPicked[position][2]=false;
                        tr.className='modal-tr';
                    }
                }
                
            }
            let allTrueFlag=true;
            let allFalseFlag=true;
            for(let check in subjectsModalPicked){ //for situations where all subjects chosen, to turn on allSubjects button and turn off others
                if(subjectsModalPicked[check][2]==false){
                    allTrueFlag=false;
                }else if(subjectsModalPicked[check][2]==true){
                    allFalseFlag=false;
                }
            }   
            if(allTrueFlag || allFalseFlag){
                clearAllSubjectsChosen(subjectsModalPicked);
                allRequiredData=structuredClone(allRequiredDataUntouchable);
                document.getElementById('modal-tr-allSubjects').className='modal-picked-tr';
            }else{
                document.getElementById('modal-tr-allSubjects').className='modal-tr';
                changeAvailableSubjectsCalendar(subjectsModalPicked);
            }
    }
    


    function clearAllSubjectsChosen(subjects){
        for(let subject in subjects){
            subjects[subject][2]=false;
            document.getElementById(`modal-tr-${subjects[subject][0]}`).className='modal-tr';
        }
    }

    function changeAvailableSubjectsCalendar(subjects){
        const newRequiredData=[];
        for(let subject of subjects){
            for(let lesson of allRequiredData.data){
                if(subject[2]==true && lesson.subject==subject[0]){
                    newRequiredData.push(lesson);
                }
            }

        }
        allRequiredData.data=newRequiredData;
        console.log(allRequiredDataUntouchable);
    }
    main(); //??? we need to replace main with different function in order to avoid unwanted requests
}