import re

# ফাইল খুলুন
with open('public/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# ফিক্স ১: কমেন্ট বাটন
old_comment_btn = '<button class="action-btn"><i class="far fa-comment"></i><span>${p.comments?.length||0}</span></button>'
new_comment_btn = '<button class="action-btn" onclick="openComments(\'${p.id}\',${JSON.stringify(p.comments||[])})"><i class="far fa-comment"></i><span>${p.comments?.length||0}</span></button>'
content = content.replace(old_comment_btn, new_comment_btn)

# ফিক্স ২: লাইক সিস্টেম
old_like = 'window.toggleLike=async(id,btn)=>{if(!currentUser)return openAuth();const lk=btn.classList.contains(\'liked\');btn.classList.toggle(\'liked\');btn.querySelector(\'i\').className=lk?\'far fa-heart\':\'fas fa-heart\';'

new_like = '''window.toggleLike=async(id,btn)=>{
  if(!currentUser)return openAuth();
  const lk=btn.classList.contains('liked');
  btn.classList.toggle('liked');
  btn.querySelector('i').className=lk?'far fa-heart':'fas fa-heart';
  const likeSpan=btn.querySelector('span');
  const currentLikes=parseInt(likeSpan.textContent)||0;
  likeSpan.textContent=lk?currentLikes-1:currentLikes+1;
  try{
    if(lk){
      await updateDoc(doc(db,'posts',id),{likes:arrayRemove(currentUser.uid)});
    }else{
      await updateDoc(doc(db,'posts',id),{likes:arrayUnion(currentUser.uid)});
    }
  }catch(e){
    console.log('Like error:',e);
    btn.classList.toggle('liked');
    likeSpan.textContent=currentLikes;
  }
};'''

if old_like in content:
    content = content.replace(old_like, new_like)

# ফিক্স ৩: ফাইল সেভ করুন
with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ সব ফিক্স সফল!")
print("📝 index.html আপডেট হয়েছে")
