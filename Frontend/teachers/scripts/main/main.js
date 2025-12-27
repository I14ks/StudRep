const errorMessage=document.getElementById('errorMessage');
const messageBox=document.getElementById('messageBox');
const thisDay=new Date();
const subjectsModalPicked=[];
let monthIterator=0;
let month;
let today=new Date(thisDay.getFullYear(), thisDay.getMonth()+monthIterator, thisDay.getDate());

let calendar;
const study_contract={
    lesson: null,
    learning_objective: null,
    email: client.email,
}

const userDataChangeFlags={
    avatar: false,
    personal_info: false,
}

let lessons_learningObjective;
// let lessons_learningObjective=[{lesson: 'IT', learning_objective: ['OGE', 'EGE', 'OLI']},
//                                {lesson: 'Math', learning_objective: ['OGE', 'EGE', 'EST']}];
// let allRequiredDataUntouchable={
//     ordered: null,
//     available: null,
// }

// let allRequiredDataUntouchable={
//   "data": [
//     {
//       "lesson": "IT",
//       "learning_objective": "OGE",
//       "first_name": "string",
//       "last_name": "string",
//       "before": [
//         {
//           "date": "2025-07-29",
//           "times_lessons": [
//             "string"
//           ]
//         },
//         {
//           "date": "2025-08-05",
//           "times_lessons": [
//             "string"
//           ]
//         }
//       ],
//       "after": [
//         {
//           "date": "2025-08-10",
//           "times_lessons": [
//             "string"
//           ]
//         }
//       ],
//       "available": [
//         {
//           "date": "2025-08-10",
//           "times_lessons": [
//             "string"
//           ]
//         }
//       ]
//     }
//   ],
//   "error": false,
//   "errorText": {
//     "additionalProp1": "Текст ошибки",
//     "additionalProp2": "Текст ошибки",
//     "additionalProp3": "Текст ошибки"
//   },
//   "additionalErrors": {}
// }

let allRequiredData = null;
// let allRequiredData = allRequiredDataUntouchable;
getAvatar(client.email,
          document.getElementById('user-avatar'),
          document.getElementById('user-profile-avatar'),);

getPersonalInfo(client.email, 
                document.getElementById('user-name'),
                document.getElementById('first-name'),
                document.getElementById('last-name'),);

getSchedule(today);
getLearningObjectives();
// main();
function main(){  

    month=jsIntoRussianMonthes(today.getMonth());
    document.getElementById('month').innerHTML=month;
    calendar=generateCalendar(today);

    console.log(allRequiredData.data);
    createVirtualCalendar(calendar, allRequiredData);
}



// lessons_learningObjective=[
//   {
//     "lerning_objective": [
//       "OGE",
//       "EGE",
//     ],
//     "lesson": "Math"
//   },
//   {
//     "lerning_objective": [
//       "OGE",
//       "LEA",
//     ],
//     "lesson": "IT"
//   }
// ];

// appendSubjectsIntoChoiceSubjectModal(lessons_learningObjective);






function allStyleIconScript(){ //!!! all subjects script
    const subjects=[];
    const icon=document.getElementById('allSubjectsIcon');
    
}
//!!! предметы с большой буквы и на русском и на английском!