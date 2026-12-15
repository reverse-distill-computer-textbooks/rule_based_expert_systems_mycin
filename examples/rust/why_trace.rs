/// Explain routing by ordered rules with explicit missing input evidence.
fn route(facts:u8)->(&'static str,Vec<(&'static str,u8)>){
    let mut trace=Vec::new();
    for (label, requires) in [("repair",1),("shelve",6)] {
        let missing=requires & !facts;
        trace.push((label,missing));
        if missing==0{return (label,trace);}
    }
    ("review",trace)
}
fn main(){
    let (answer,trace)=route(6);
    for (label,missing) in trace {println!("{label}: missing {missing}");}
    println!("route: {answer}");
}
#[test]
fn compare_table(){
    let routes=["review","repair","review","repair","review","repair","shelve","repair"];
    for (facts,expected) in routes.into_iter().enumerate(){
        let (answer,trace)=route(facts as u8);
        assert_eq!(answer,expected);
        assert_eq!(trace[0],("repair",if facts%2==0 {1}else{0}));
        assert_eq!(trace.len(),if facts%2==0 {2}else{1});
        if trace.len()==2 {assert_eq!(trace[1],("shelve",6-(facts as u8 & 6)));}
    }
}
