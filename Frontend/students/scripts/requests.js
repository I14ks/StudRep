async function postRequest(url, json, jwt){
    const headers={'Content-Type': 'application/json',};

    if(typeof jwt != 'undefined'){
        headers.Autorization=jwt;
    }

    const requestOptions={
        method: 'POST',
        headers,
        body: JSON.stringify(json),
    };

    try{
        const response=await fetch(url, requestOptions);
        const json = await response.json();

        if(response.ok){
            return {ok: true, data: json.data};
        }else{
            return {ok: false, errorText: json.errorText};
        }

    }catch(error){
        console.log(error);
        return {ok: false, hardwareError: error};
    }
}

async function getRequest(url, parameters, jwt){
    
    let urlParams=new URL(url);
    if(parameters!=null){
        for(let parameter of parameters){
            urlParams.searchParams.append(parameter[0], parameter[1]);
        }
    }

    const headers={};

    if(typeof jwt != 'undefined'){
        headers.Autorization=jwt;
    }

    try{
        const response = await fetch(urlParams, headers);
        const json = await response.json();

        if(response.ok){
            return {ok: true, data: json.data,};
        }else{
            return {ok: false, errorText: json.errorText,};
        }

    }catch(error){
        console.log(error);
        return {ok: false, hardwareError: error};
    }
}

async function putRequest(url, json, jwt){
    const headers = {'Content-Type': 'application/json',};

    if(typeof jwt !='undefined'){
        headers.Autorization=jwt;
    }

    const requestOptions={
        method: 'PUT',
        headers,
        body: JSON.stringify(json),
    };

    try{
        const response = await fetch(url, requestOptions);
        const json = await response.json();

        if(response.ok){
            return {ok: true, data: json.data};
        }else{
            return {ok: false, errorText: json.errorText};
        }

    }catch(error){
        console.log(error);
        return {ok: false, hardwareError: error};
    }
}

async function postImageRequest(url, data, jwt){
    const headers={'Content-Type': 'multipart/form-data',};

    if(typeof jwt != 'undefined'){
        headers.Autorization=jwt;
    }

    const requestOptions={
        method: 'POST',
        body: data,
    }

    try{
        const response = await fetch(url, requestOptions);
        const json = await response.json();

        if(response.ok){
            return {ok: true, data: json.data};
        }else{
            return {ok: false, errorText: json.errorText};
        }
        
    }catch(error){
        console.log(error);
        return {ok: false, hardwareError: error};
    }


}