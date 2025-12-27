function createObserver(element){
    const options={
        root: null,
        rootMargin: '0px',
        threshold: buildThreshold(20),
    }

    const observer = new IntersectionObserver(handleIntersect, options);
    observer.observe(element);
}

createObserver(document.getElementById('header'));
// createObserver(document.getElementById('before-why-we-line'));


function buildThreshold(step){
    const threshold=[];
    for(let i=0; i<=100; i+=step){
        threshold.push(i/100);
    }
    // return threshold;
    return 1;
}

function handleIntersect(entries, observer){
    console.log(entries);
    if(entries[0].isIntersecting){
        entries[0].target.className='flex topAnimation';
    }else if(entries[1].isIntersecting){
        // const oldClass=entries[1].target.className;
        // entries[1].target.className=oldClass+'topAnimation';
    }
}

async function sendUserData(){
    const response =await getServerResponse(
        'https://subscribe.tiktok',
        {name: 'i14cks'}
    );
}

