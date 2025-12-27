function changeAvatar(input, user_avatar, user_profile_avatar, button){
    let url=new FileReader();
    let file=input.files[0];
    url.onloadend=function(){
        user_avatar.style.backgroundImage=`url(${url.result})`;
        user_profile_avatar.style.backgroundImage=`url(${url.result})`;
        userDataChangeFlags.avatar=true;
        button.style.display='block';
    }

    if(file){
        url.readAsDataURL(file);
    }
}