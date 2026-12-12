import {expansionPlans} from './expansion-plans';
export const subjectFamilies=[
 {id:'science',title:'Natural sciences',description:'Matter, life, Earth, and the universe'},
 {id:'math',title:'Mathematics & probability',description:'Patterns, data, uncertainty, and models'},
 {id:'technology',title:'Computing & AI',description:'Programs, intelligence, and secure systems'},
 {id:'engineering',title:'Engineering & built worlds',description:'Machines, infrastructure, energy, and spaceflight'},
 {id:'society',title:'People, history & society',description:'Culture, institutions, reasoning, and place'},
 {id:'arts',title:'Arts, language & expression',description:'Writing, images, music, film, and communication'},
 {id:'business',title:'Business & finance',description:'Organizations, markets, money, and operations'},
 {id:'living',title:'Health, food & living systems',description:'Food production, nutrition, and population health'}
];
const original:Record<string,string>={ai:'technology',agents:'technology',infra:'engineering',betting:'math',models:'math',pcb:'engineering',math:'math',physics:'science',chemistry:'science',biology:'science',astronomy:'science',earth:'science',history:'society',philosophy:'society',psychology:'society',economics:'society',programming:'technology',cyber:'technology'};
export function familyForCourse(id:string){return original[id]||expansionPlans.find(c=>c.id===id)?.family||'society';}
