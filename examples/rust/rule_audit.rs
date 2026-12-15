/// Detect rules that disagree for at least one shared input.
fn conflict(a:u8,b:u8,e:bool,c:u8,d:u8,f:bool)->bool{
    e != f && ((a | c) & (b | d)) == 0
}
fn main(){println!("overlap: {}",conflict(1,0,true,2,0,false));}
#[test]
fn compare_models(){
    for a in 0..8 {for b in 0..8 {for c in 0..8 {for d in 0..8{
        if a&b != 0 || c&d != 0 {continue;}
        for e in [false,true] {for f in [false,true] {
            let expected=(0..8).any(|s|e!=f && s&a==a && s&b==0 && s&c==c && s&d==0);
            assert_eq!(conflict(a,b,e,c,d,f),expected);
        }}
    }}}}
}
