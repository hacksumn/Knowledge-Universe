import {allLessons} from './curriculum';
export type LearningProgress={version:1;completed:string[];notes:Record<string,string>;lastLesson:string|null};
export const progressKey='knowledge-universe-learning-v1';
export const emptyProgress=():LearningProgress=>({version:1,completed:[],notes:{},lastLesson:null});
const ids=new Set(allLessons.map(l=>l.id));
export function parseProgress(raw:string|null):LearningProgress{
 try{const data=JSON.parse(raw||'null');if(!data||data.version!==1)return emptyProgress();const notes:Record<string,string>={};if(data.notes&&typeof data.notes==='object')for(const [key,value] of Object.entries(data.notes)){if(ids.has(key)&&typeof value==='string')notes[key]=value.slice(0,20000);}
 return {version:1,completed:Array.isArray(data.completed)?[...new Set<string>(data.completed.filter((id:unknown):id is string=>typeof id==='string'&&ids.has(id)))]:[],notes,lastLesson:typeof data.lastLesson==='string'&&ids.has(data.lastLesson)?data.lastLesson:null};}catch{return emptyProgress();}
}
export function completeLesson(progress:LearningProgress,id:string,answer:number):LearningProgress{
 const lesson=allLessons.find(l=>l.id===id);if(!lesson||answer!==lesson.correct)return progress;
 return {...progress,completed:[...new Set([...progress.completed,id])],lastLesson:id};
}
