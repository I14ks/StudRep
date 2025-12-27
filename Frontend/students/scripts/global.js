const sever='127.0.0.1:7000';

const client={
    name: 'null',
    surname: 'null',
    birthdate: '2005-04-23',
    email: 'user@example.com',
    phone: '+7 (985) 170-12-44',
    password: 'AAAAAAAAA',
    avatar: 'https://i.pinimg.com/736x/c3/de/ed/c3deed34a3f17b013488d44393cc6658.jpg',
}

function monkeySwitch(monky, passwordField){
    if(monky.innerHTML=="🙈"){
        monky.innerHTML="🙉";
        passwordField.type="text";
    }else{
        monky.innerHTML="🙈";
        passwordField.type="password";
    }
}

function checkEmail(email){
return /^[a-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*@(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$/.test(email.value);
}

function checkName(name){
    return /^([а-яё]+|[a-z]+)$/i.test(name);
}

function checkBirthdate(birthdate){
    if(birthdate==""){
        return "empty";
    }else if(((new Date()-new Date(birthdate))/31536000000)<18){
        return "tooLowAge";
    }else if(((new Date()-new Date(birthdate))/31536000000)>110){
        return "tooHighAge";
    }else{
        return "ok";
    }
}

function checkPhoneNumber(phone){
    return /^(8|\+7\s)(\s|\(|-)?(\d{3})(\s|\)|-)\s?(\d{3})(\s|-)?(\d{2})(\s|-)?(\d{2})$/gm.test(phone.value);
}

function checkPassword(password){
    let value=password.value;
    if(value==""){
        return "empty";
    }else if(value.length<8){
        return "tooShort";
    }else{
        return "ok";
    }
}


function phoneNumberEventListeners(phone){
    phone.addEventListener("keyup", function (e) {
        let value=phone.value;
        let length=phone.value.length;
        if(value==""){
            e.preventDefault();
            phone.value="+7 ("
        }else if(e.key!="Backspace"){
            if(length==7){
                phone.value+=") ";
            }else if(length==12){
                phone.value+="-";
            }else if(length==15){
                phone.value+="-";
            }
        }else if(e.key=="Backspace"){
            if(length==16){
                phone.value=phone.value.substring(0, length-1);
            }else if(length==13){
                phone.value=phone.value.substring(0, length-1);
            }else if(length==9){
                phone.value=phone.value.substring(0, length-2);
            } 
        }
    });

    phone.addEventListener('keydown', (e)=>{
        let length=phone.value.length;
        if(e.key!="Backspace"){
            if(length<4){
                e.preventDefault();
                phone.value=`+7 (${e.key}`;
            }else if(length==7){
                e.preventDefault();
                phone.value+=`) ${e.key}`;
            }else if(length==8){
                e.preventDefault();
                phone.value+=` ${e.key}`;
            }else if(length==18 && !(e.ctrlKey && (e.key=='c' || e.key=='C'))){
                e.preventDefault();
            }else if(length==12 || length==15){
                e.preventDefault();
                phone.value+=`-${e.key}`;
            }
        }
    });
}

function phoneNumberHelper(phone){
    if(phone.value==""){
        phone.value+="+7 (";
    }
}
