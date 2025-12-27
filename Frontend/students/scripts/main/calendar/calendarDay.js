function openCalendarDay(date, modalBG, modal, header_date, tbody_available, tbody_ordered, ordered_H1, verticalBar_H1, available_H1){
    const date_split=date.id.split('-');
    header_date.innerHTML=`${date_split[2]}.${date_split[1]}.${date_split[0]}:`;
    modal.style.display='block';
    modalBG.style.display="flex";
    for(let day of allRequiredData.data){
        for(let before of day.before){
            if(before.date==date.id){
                for(let time of before.times){
                    tbody_ordered.innerHTML+=`<tr class="modal-tr">
                                                 <td class="left-td">${switchTime(time)}</td>
                                                 <td class="center-1-td"><img src="../images/main/subjects/${day.subject}.svg" alt=""></td>
                                                 <td class="center-2-td">${englishIntoRussianSubjects(day.subject)}</td>
                                                 <td class="right-td">${day.first_name} ${day.last_name}</td>
                                              </tr>`;
                }
            }
        }
        for(let after of day.after){
            if(after.date==date.id){
                for(let time of after.times){
                    tbody_ordered.innerHTML+=`<tr class="modal-tr">
                                                 <td class="left-td">${switchTime(time)}</td>
                                                 <td class="center-1-td"><img src="../images/main/subjects/${day.subject}.svg" alt=""></td>
                                                 <td class="center-2-td">${englishIntoRussianSubjects(day.subject)}</td>
                                                 <td class="right-td">${day.first_name} ${day.last_name}</td>
                                              </tr>`;
                }
            }
        }
        for(let available of day.available){
            if(available.date==date.id){
                for(let time of available.times){
                    tbody_available.innerHTML+=`<tr class="modal-tr">
                                                 <td class="left-td">${switchTime(time)}</td>
                                                 <td class="center-1-td"><img src="../images/main/subjects/${day.subject}.svg" alt=""></td>
                                                 <td class="center-2-td">${englishIntoRussianSubjects(day.subject)}</td>
                                                 <td class="right-td">${day.first_name} ${day.last_name}</td>
                                              </tr>`;
                }
            }
        }
    }

    if(tbody_ordered.innerHTML!="" && tbody_available.innerHTML!=""){
        tbody_ordered.style.display='block';
        ordered_H1.style.display="block";
        ordered_H1.className='modalH1-helper underline';
        available_H1.style.display="block";
        verticalBar_H1.style.display="block";
    }else if(tbody_ordered.innerHTML!=""){
        tbody_ordered.style.display='block';
        ordered_H1.style.display="block";
        ordered_H1.className="modalH1-helper underline";
    }else if(tbody_available.innerHTML!=""){
        available_H1.style.display="block";
        tbody_ordered.style.display='none';
        tbody_available.style.display='block';
        available_H1.className="modalH1-helper underline";
    }

}

function closeCalendarDay(calendar_ordered, calendar_available, ordered_H1, available_H1, verticalBar_H1, modal, modalBG){
    calendar_ordered.innerHTML='';
    calendar_available.innerHTML='';
    calendar_ordered.style.display='none';
    calendar_available.style.display='none';

    ordered_H1.style.display='none';
    available_H1.style.display='none';
    verticalBar_H1.style.display='none';

    ordered_H1.className="modalH1-helper";
    available_H1.className="modalH1-helper";

    modal.style.display='none';
    modalBG.style.display='none';
}