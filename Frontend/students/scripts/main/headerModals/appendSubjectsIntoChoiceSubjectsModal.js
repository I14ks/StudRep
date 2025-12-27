function appendSubjectsIntoChoiceSubjectModal(lessons_objectives){
    let subjects="";
    for(let subject in lessons_objectives){
        subjects+=`<div class="pick-subject-aim-modal flex unselectable" id="subject-modal-${lessons_objectives[subject].lesson}" onclick="goToSubjectAimModal(this)">
                      <img src="../images/main/subjects/${lessons_objectives[subject].lesson}.svg" alt="">
                      <p class="modal-subject-name">${englishIntoRussianSubjects(lessons_objectives[subject].lesson)}</p>
                  </div>`;
    }
    document.getElementById('subjects-objectives').innerHTML=subjects;
}