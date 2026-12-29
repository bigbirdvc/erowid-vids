// The choice lives in the address (#lsd), so it can be shared and the back button keeps it.
const pick=document.getElementById('drug'),items=[...document.querySelectorAll('.films li')];
const show=()=>{const h=location.hash.slice(1);pick.value=[...pick.options].some(o=>o.value===h)?h:'';for(const li of items)li.hidden=!!pick.value&&li.dataset.drug!==pick.value};
pick.addEventListener('change',()=>{history.replaceState(null,'',pick.value?'#'+pick.value:location.pathname+location.search);show()});
addEventListener('hashchange',show);addEventListener('pageshow',show);show();
