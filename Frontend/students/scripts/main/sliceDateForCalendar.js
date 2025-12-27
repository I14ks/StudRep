function sliceDateForCalendar(date){
            if(date.slice(8,9)==0){
                return date.slice(9,10);
            }else{
                return date.slice(8,10);
            }
}