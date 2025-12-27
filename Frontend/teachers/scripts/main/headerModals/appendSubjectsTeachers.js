function appendSubjectsTeachers(schedule){
    const modal=document.getElementById('subjects-teachers');

    if(schedule.data.length!=0){
        let date=schedule.data;
        let html=`  <tr class="modal-picked-tr" id="modal-tr-allSubjects" onclick="isolateSubject(this)">
                        <td class="left-td"><img src="../images/main/subjects/${date[0].subject}.svg" alt=""></td>
                        <td class="center-td">Все предметы</td>
                        <td class="right-td">StudRep</td>
                    </tr>`;
        for(let obj of date){
            subjectsModalPicked.push([obj.subject, `${obj.first_name} ${obj.last_name}`, false]);
            html+=` <tr class="modal-tr" id="modal-tr-${obj.subject}" onclick="isolateSubject(this)">
                        <td class="left-td"><img src="../images/main/subjects/${obj.subject}.svg" alt=""></td>
                        <td class="center-td">${englishIntoRussianSubjects(obj.subject)}</td>
                        <td class="right-td">${obj.first_name} ${obj.last_name}</td>
                    </tr>`;
        }
        modal.innerHTML=html;
    }else{
        modal.innerHTML=`  <tr class="modal-picked-tr" id="modal-tr-allSubjects" onclick="isolateSubject(this)">
                        <td class="left-td"><img src="../images/main/subjects/IT.svg" alt=""></td>
                        <td class="center-td">У вас нет доступных предметов в этом месяце</td>
                        <td class="right-td">StudRep</td>
                    </tr>`;
    }
}