function nextMonth(){
    monthIterator++;
    today=new Date(thisDay.getFullYear(), thisDay.getMonth()+monthIterator, thisDay.getDate());
    getSchedule(today);
    main();
}
function previousMonth(){
    monthIterator--;
    today=new Date(thisDay.getFullYear(), thisDay.getMonth()+monthIterator, thisDay.getDate());
    getSchedule(today);
    main();
}