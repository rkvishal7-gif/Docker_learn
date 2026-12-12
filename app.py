from flask import Flask, request, jsonify
import sys

app = Flask(__name__)
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def find_winner(board):
    for a, b, c in LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if all(board):
        return "draw"
    return None

PAGE = """<!DOCTYPE html><html><head><title>XO Game</title>
<style>body{font-family:Arial;text-align:center} .board{display:grid;grid-template-columns:repeat(3,100px);gap:5px;justify-content:center} .cell{width:100px;height:100px;font-size:40px} button{font-size:18px;padding:10px}</style>
</head><body><h1>XO Game - Python 3.9</h1><h2 id="status">X's turn</h2>
<div class="board" id="board"></div><br><button onclick="reset()">Restart</button>
<script>
let board=["","","","","","","","",""], turn="X";
function draw(){
  let b=document.getElementById("board"); b.innerHTML="";
  board.forEach((v,i)=>{
    let btn=document.createElement("button"); btn.className="cell"; btn.textContent=v;
    btn.onclick=()=>play(i); b.appendChild(btn);
  });
  document.getElementById("status").textContent = turn + "'s turn";
}
function reset(){ board=["","","","","","","","",""]; turn="X"; draw(); }
async function play(i){
  if(board[i]) return;
  board[i]=turn;
  let r=await fetch("/check",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({board:board})});
  let d=await r.json();
  draw();
  if(d.winner){ document.getElementById("status").textContent = d.winner=="draw" ? "Draw!" : d.winner+" wins!"; }
  else { turn = turn=="X" ? "O" : "X"; draw(); }
}
reset();
</script></body></html>"""

@app.route("/")
def home():
    version = f"{sys.version_info.major}.{sys.version_info.minor}"
    return PAGE.replace("PY_VERSION", version)

@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()
    board = data.get("board", [""]*9)
    return jsonify({"winner": find_winner(board)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
