function jsIntoRussianMonthes(month){
    switch(month){
        case 0:
            return 'Январь';
        case 1:
            return 'Февраль';
        case 2:
            return 'Март';
        case 3:
            return 'Апрель';
        case 4:
            return 'Май';
        case 5:
            return 'Июнь';
        case 6:
            return 'Июль';
        case 7:
            return 'Август';
        case 8:
            return 'Сентябрь';
        case 9:
            return 'Окрябрь';
        case 10:
            return 'Ноябрь';
        case 11:
            return 'Декабрь';
        
    }
}

function englishIntoRussianSubjects(subject){
    switch(subject){
        case 'IT':
            return 'Информатика';
        case 'Math':
            return 'Математика';
        case 'Chemistry':
            return 'Химия';
        case 'Physics':
            return 'Физика';
        case 'Russian':
            return 'Русский';
        case 'Biology':
            return 'Биология';
    }
}

function englishIntoRussianAims(aim){
    switch(aim){
        case 'OGE':
            return 'Подготовка к ОГЭ';
        case 'EGE':
            return 'Подготовка к ЕГЭ';
        case 'OLI':
            return 'Подготовка к олимпиаде';
        case 'EST':
            return 'Улучшение оценок';
        case 'LEA':
            return 'Интерес к предмету';
    }
}