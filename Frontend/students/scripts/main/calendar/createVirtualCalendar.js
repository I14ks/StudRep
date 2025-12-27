function createVirtualCalendar(calendar, allRequiredData){
    if(allRequiredData!=null && allRequiredData.length!=0){
        for(let date in calendar){
            for(let lesson of allRequiredData.data){
                if(lesson.before.length>0){
                    for(let before of lesson.before){
                        if(before.date==calendar[date]){
                            console.log(before);
                            calendar[date]={
                                date: before.date,
                                class: 'ordered_before',
                                ordered: {
                                    [lesson.lesson]: before.times_lessons,
                                }
                            }
                        }else if(before.date==date.date){
                            calendar[date].ordered[lesson.lesson]=before.times_lessons;
                        }
                    }
                }
            }
            for(let lesson of allRequiredData.data){
                if(lesson.after.length>0){
                    for(let after of lesson.after){
                        if(after.date==calendar[date]){
                            calendar[date]={
                                date: after.date,
                                class: 'ordered_after',
                                ordered:{
                                    [lesson.lesson]: after.times_lessons,
                                } 
                            }
                        }else if(after.date==calendar[date].date){
                            calendar[date].ordered[lesson.lesson]=after.times_lessons;
                        }
                    }
                }
            }
            for(let lesson of allRequiredData.data){
                if(lesson.available.length>0){
                    for(let available of lesson.available){
                        if(calendar[date].date==available.date && 
                        calendar[date].class!='available'){
        
                            calendar[date].available={
                                [lesson.lesson]: available.times_lessons,
                            } 
                            calendar[date].class='ordered_available';
        
                        //в данном случае calendar[date] может быть объектом или строкой (датой)
                        //если не объект => то calendar[date].class == 'undefind' => перый if не сработает, второй сработает
                        //если объект => сработает первый if и не сработает второй
                        }else if(available.date==calendar[date]){ 
                            calendar[date]={
                                date: available.date,
                                class: 'available',
                                available:{
                                [lesson.lesson]: available.times_lessons,
                                } 
                            }
        
                        }
                    }
                }
            }

        }
        for(let others in calendar){
            if(typeof calendar[others]!='object'){
                calendar[others]={date: calendar[others], class: 'empty'};
            };

            if(monthIterator==0 && new Date(calendar[others].date)<new Date(today.getFullYear(), today.getMonth(), today.getDate())){
                calendar[others].time_position='before';
            }else{
                calendar[others].time_position='after';
            }

            if(new Date(calendar[others].date).getMonth()!=today.getMonth()){
                calendar[others].month='other';
            }else{
                calendar[others].month='this';
            };
            
        }
    }else{
        for(let others in calendar){
            if(typeof calendar[others]!='object'){
                calendar[others]={date: calendar[others], class: 'empty'};
            };

            if(monthIterator==0 && new Date(calendar[others].date)<new Date(today.getFullYear(), today.getMonth(), today.getDate())){
                calendar[others].time_position='before';
            }else{
                calendar[others].time_position='after';
            }

            if(new Date(calendar[others].date).getMonth()!=today.getMonth()){
                calendar[others].month='other';
            }else{
                calendar[others].month='this';
            };
            
        }
    }
    
    paintCalendar(calendar);
}