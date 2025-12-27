function generateCalendar(today){
    const year=today.getFullYear();
    const month=today.getMonth();

    const days=[];

    const date=new Date(year, month);

    for(let pre_date=date, i=0; pre_date.getDay()!=1; i--){
        pre_date=new Date(year, month, i);
        days.unshift(generateDate(pre_date));
    }

    for(let now_date=date, i=1; now_date.getMonth()==month; i++){
        days.push(generateDate(now_date));
        now_date=new Date(year, month, 1+i);
    }

    const postDate=new Date(year, month+1, 0);

    if(postDate.getDay()!=0){
        for(let post_date=postDate, i=1; post_date.getDay()!=0; i++){
            post_date=new Date(year, month+1, i);
            days.push(generateDate(post_date));
        }
    }
    return days;
}