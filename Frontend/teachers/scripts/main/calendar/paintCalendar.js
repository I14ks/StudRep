function paintCalendar(calendar){
    let calendarPainted="<tr>";
    for(let day in calendar){
        if(day%7==0){
            calendarPainted+="</tr><tr>";
        }
        let className='';
        let onclick="";
        let calendarDay='';
            if(calendar[day].class=='empty'){
                onclick=`onclick="openCalendarDay(this,
                                  document.getElementById('modalBG'),
                                  document.getElementById('modal-calendar-day'),
                                  document.getElementById('modal-calendar-day-date'),
                                  document.getElementById('modal-calendar-day-available'),
                                  document.getElementById('modal-calendar-day-ordered'),
                                  document.getElementById('modal-calendar-day-newLesson'),
                                  document.getElementById('modalH1-ordered'),
                                  document.getElementById('modalH1-verticalBar-1'),
                                  document.getElementById('modalH1-available'),
                                  document.getElementById('modalH1-newLesson'),
                                  document.getElementById('modalH1-verticalBar-2'),
                                  document.getElementById('subjectsThatWeCanTeachHolder'))"`;
                if(calendar[day].month=='other'){
                    className='other-month';
                }else{
                    if(calendar[day].time_position=='before'){
                        className='empty-before';
                    }else{
                        className='empty-after';
                    }
                }
            }else{
                onclick=`onclick="openCalendarDay(this,
                                  document.getElementById('modalBG'),
                                  document.getElementById('modal-calendar-day'),
                                  document.getElementById('modal-calendar-day-date'),
                                  document.getElementById('modal-calendar-day-available'),
                                  document.getElementById('modal-calendar-day-ordered'),
                                  document.getElementById('modal-calendar-day-newLesson'),
                                  document.getElementById('modalH1-ordered'),
                                  document.getElementById('modalH1-verticalBar-1'),
                                  document.getElementById('modalH1-available'),
                                  document.getElementById('modalH1-newLesson'),
                                  document.getElementById('modalH1-verticalBar-2'),
                                  document.getElementById('subjectsThatWeCanTeachHolder'))"`;
                if(calendar[day].class=='ordered_before'){
                     className='ordered-before';
                }else if(calendar[day].class=='ordered_after'){
                    className='ordered-after';
                }else if(calendar[day].class=='available'){
                    className='available';
                }else if(calendar[day].class=='ordered_available'){
                    className='ordered-available';
                }
            }

            calendarDay=sliceDateForCalendar(calendar[day].date);
            calendarPainted+=`<td id="${calendar[day].date}" class="${className} unselectable" ${onclick}>
                                <div class="flex">
                                    <div class="subject" id="subjects${calendar[day]}"></div>
                                    <p class="date">${calendarDay}</p>
                                </div>
                              </td>`
        }
    document.getElementById('tbody').innerHTML=calendarPainted;
}

