async function signup(name, surname, birthdate, email, phone, password, passwordConfirmation){
    const header=document.getElementById('header');
    const errorMessage=document.getElementById('errorMessage');

    const val_name=name.value;
    const val_surname=surname.value;
    const val_bithdate=birthdate.value;
    const val_email=email.value;
    const val_phone=phone.value;
    const val_password=password.value;
    
    let birthChecker=checkBirthdate(birthdate.value);
    let passwordChecker=checkPassword(password);

    if(!checkName(name.value.trim())){
        name.className='error';
        header.innerHTML="Внимание!";
        errorMessage.innerHTML="Введено недопустимое имя!";
    }else if(!checkName(surname.value)){
        surname.className='error';
        header.innerHTML="Внимание!";
        errorMessage.innerHTML="Введена недопустимая фамилия!";
    }else if(birthChecker!='ok'){
        header.innerHTML="Внимание!";
        birthdate.className='error';


        switch(birthChecker){
            case 'empty':
                errorMessage.innerHTML="Дата рождения не может остаться пустой!";
                break;
            case 'tooLowAge':
                errorMessage.innerHTML="Вы слишком молоды чтобы зарегистрироваться!";
                break;
            case 'tooHighAge':
                errorMessage.innerHTML="Извините, нашим сервисом могут пользоваться только живые люди!";
                break;
        }       
    }else if(!checkEmail(email)){
        header.innerHTML="Внимание!";
        errorMessage.innerHTML="Вероятно такой почты не существует...";
        email.className='error';
    }else if(!checkPhoneNumber(phone)){
        header.innerHTML="Внимание!";
        errorMessage.innerHTML="Телефон должен быть формата: +7 (985) 170-12-44";
        phone.className='error';
    }else if(passwordChecker!="ok"){
        header.innerHTML="Внимание!";
        password.className='password error';
        switch(passwordChecker){
            case 'empty':
                errorMessage.innerHTML=`Поле "Пароль" не может быть пустым`;
                break;
            case 'tooShort':
                errorMessage.innerHTML=`Длинна пароля должна быть не менее 8 символов`;
                break;
        }
    }else if(password.value!=passwordConfirmation.value){
        header.innerHTML="Внимание!";
        errorMessage.innerHTML="Пароли не совпадают!";
        passwordConfirmation.className='password error';
    }else{


            const response=await postRequest(
                `http://${sever}/api/clients/authentification/signup/`,
                {
                    first_name: val_name,
                    last_name: val_surname,
                    birthdate: val_bithdate,
                    email: val_email,
                    phonenumbers: val_phone,
                    password: val_password,
                    password_confirmation: val_password,
                },
            );
            
            if(response.ok){
                client.name=val_name;
                client.surname=val_surname;
                client.birthdate=val_bithdate;
                client.email=val_email;
                client.phone=val_phone;
                client.password=val_password;
    
                location.href='signup-code.html';
            }else{
                if(typeof response.errorText!='undefined'){
                    header.innerHTML='Внимание!';
                    errorMessage.innerHTML='Ошибка сервера!';
                    console.log(response.errorText);
                }else if(typeof response.hardwareError!='undefined'){
                    header.innerHTML='Внимание!';
                    errorMessage.innerHTML='Медленное интернет соединение или отказ сервера!';
                    console.log(response.hardwareError);
                }
            }
        }
    }


function errorCleaner(){
    document.getElementById('header').innerHTML='Добро пожаловать!';
    document.getElementById('errorMessage').innerHTML="";

    document.getElementById('name').className='';
    document.getElementById('surname').className='';
    document.getElementById('birthdate').className='';
    document.getElementById('email').className='';
    document.getElementById('phone').className='';
    document.getElementById('password').className='password';
    document.getElementById('passwordConfirmation').className='password';
}

function changeTextFieldToDateField(field){
    field.type='date';
    field.focus();
}