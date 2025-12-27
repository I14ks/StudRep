function arrowForward(form, avatar, header, paragraph){
    form.className='flex formGoOutLeftAnimation';
    setTimeout(goInLeft, 700, form);
}

function arrowBackward(form, avatar, header, paragraph){ // info in header, paragraph and avatar will be replace with server info
    form.className='flex formGoOutRightAnimation';
    setTimeout(goInRight, 700, form);
}

function goInLeft(form){
    form.className='flex formGoInLeftAnimation';
}

function goInRight(form){
    form.className='flex formGoInRightAnimation';
}

function goToPage(page){
    // location.href=`http://${server}/authorization/${page}`;
    location.href=`../authorization/${page}`;
}

function startWebPageAnimation(element, classToUseOnIt, classThatAlreadyThere){
    element.className=`${classToUseOnIt} ${classThatAlreadyThere}`;
}