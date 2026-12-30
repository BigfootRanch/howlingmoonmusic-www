/* Build Your Own Bundle — Preview + Cart + Stripe Checkout */
(function() {
  'use strict';

  function closeMob() { document.getElementById('mobNav').classList.remove('open'); }
  window.closeMob = closeMob;

  var selected = [];
  var currentAudio = null;
  var currentCard = null;

  // Cart → the pick-your-songs page (downloads/my-bundle.html) with these songs pre-ticked; that page
  // opens an itemised Stripe Checkout listing every title (2026-10-03 — no more pay-first, pick-later).
  var PICKER = '/downloads/my-bundle.html?tier=';
  var tiers = [
    {min:3, price:'$4.99', per:'$1.66/song', url:PICKER + '3'},
    {min:5, price:'$6.99', per:'$1.40/song', url:PICKER + '5'},
    {min:10, price:'$9.99', per:'$1.00/song', url:PICKER + '10'}
  ];

  function catNorm(t) { return String(t || '').toLowerCase().replace(/&/g, 'and').replace(/['\u2019]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  var catByTitle = {};
  (window.HM_MUSIC_CATALOG || []).forEach(function(s) { catByTitle[catNorm(s.t)] = s.id; });
  // a few cart labels differ from the catalog titles
  var CART_ALIAS = { 'twinkle': 'twinkle twinkle little bitch', 'never let go': 'never let go hand in hand', 'christmas puppy': 'puppy christmas' };
  function cartIds() {
    var out = [];
    selected.forEach(function(t) {
      var k = catNorm(t);
      var id = catByTitle[k] || catByTitle[CART_ALIAS[k] || ''];
      if (id && out.indexOf(id) < 0) out.push(id);
    });
    return out;
  }

  function updateCart() {
    var bar = document.getElementById('cartBar');
    var count = document.getElementById('cartCount');
    var tier = document.getElementById('cartTier');
    var btn = document.getElementById('cartCheckout');
    if (selected.length === 0) { bar.classList.remove('show'); return; }
    bar.classList.add('show');
    count.textContent = selected.length + ' song' + (selected.length !== 1 ? 's' : '') + ' selected';
    var best = null;
    for (var i = tiers.length - 1; i >= 0; i--) {
      if (selected.length >= tiers[i].min) { best = tiers[i]; break; }
    }
    if (!best) best = tiers[0];
    if (selected.length < 3) {
      tier.textContent = 'Pick ' + (3 - selected.length) + ' more for ' + tiers[0].price;
      btn.textContent = 'Need ' + (3 - selected.length) + ' more';
      btn.href = '#';
      btn.onclick = null;
      btn.style.opacity = '.5';
    } else {
      tier.textContent = best.price + ' (' + best.per + ')';
      btn.textContent = 'Checkout \u2014 ' + best.price;
      var ids = cartIds();
      btn.href = best.url + (ids.length ? '&pre=' + encodeURIComponent(ids.slice(0, best.min).join(',')) : '');
      btn.onclick = null;
      btn.style.opacity = '1';
    }
  }

  function clearCart() {
    selected = [];
    document.querySelectorAll('.song-preview.selected').forEach(function(c) { c.classList.remove('selected'); });
    updateCart();
  }
  window.clearCart = clearCart;

  function toggleSelect(card, title) {
    var idx = selected.indexOf(title);
    if (idx >= 0) {
      selected.splice(idx, 1);
      card.classList.remove('selected');
    } else {
      selected.push(title);
      card.classList.add('selected');
    }
    updateCart();
  }

  function previewSong(card, audioFile) {
    if (currentAudio) { currentAudio.pause(); currentAudio = null; }
    if (currentCard) { currentCard.classList.remove('playing'); }
    if (currentCard === card) { currentCard = null; return; }
    currentCard = card;
    card.classList.add('playing');
    var audio = new Audio(audioFile);
    audio.volume = 0.8;
    audio.play().catch(function() { card.classList.remove('playing'); });
    audio.onended = function() { card.classList.remove('playing'); currentCard = null; currentAudio = null; };
    currentAudio = audio;
  }

  // Song catalog with audio file mappings
  var songs = [
    {t:"Almost Called",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/05-almost-called-daaaf6.m3u8"},{t:"Barefoot Beach Beauty",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/barefoot-beach-beauty-4b13fb.m3u8"},
    {t:"Bigfoot Lives Here",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/bigfoot-lives-here-bigfoot-leonberger-ranch-anthem-9cb745.m3u8"},{t:"Booty Boom Boom",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/10-booty-boom-boom-26b8fb.m3u8"},
    {t:"Breathe",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/breathe-5084bc.m3u8"},{t:"Choke On The Wine",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/choke-on-the-wine-20f1c6.m3u8"},
    {t:"Christmas Puppy",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/puppy-christmas-5f86ab.m3u8"},{t:"Christmas on the Beach",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/christmas-on-the-beach-1e2048.m3u8"},
    {t:"Coconut Kiss",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/coconut-kiss-c05848.m3u8"},{t:"Coffee Constellation",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/03-coffee-constellation-68f5df.m3u8"},
    {t:"Cotton Candy",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/11-cotton-candy-e40884.m3u8"},
    {t:"Crackhead Queen",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/crackhead-queen-f580a4.m3u8"},{t:"Daddy's Eyes",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/daddys-eyes-186092.m3u8"},
    {t:"Don't Be a Mr. Magoo",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/dont-be-a-mr-mcgoo-remix-59130c.m3u8"},{t:"Don't Cry At My Funeral",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/don-t-cry-1-597dc2.m3u8"},
    {t:"Down Under",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/04-down-under-c55844.m3u8"},{t:"Drown Me in Slobbery Kisses",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/drown-me-in-slobbery-kisses-unleashed-album-v2-636c8e.m3u8"},
    {t:"Drown in the Bottle",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/08-drown-in-the-bottle-166776.m3u8"},{t:"Drowning In My Tears",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/08-drowning-in-my-tears-29eda2.m3u8"},
    {t:"Enchanted Green Haze",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/04-enchanted-green-haze-0263ba.m3u8"},{t:"Endless Summer Heat",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/03-endless-summer-heat-8f825e.m3u8"},
    {t:"Favorite Mistake",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/favorite-mistake-81e437.m3u8"},{t:"Fields of Gold",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/fields-of-gold-ed87d7.m3u8"},
    {t:"Fireflies & Fireworks",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/fireflys-fireworks-1-133e55.m3u8"},
    {t:"Floating",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/02-floating-5751c7.m3u8"},{t:"Gaslight & Glitter",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/gaslight-glitter-3a1f39.m3u8"},
    {t:"Ghost Wanted Dead or Alive",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/06-ghost-wanted-dead-or-alive-af1004.m3u8"},{t:"God Is Good To Me",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/god-is-good-to-me-8ff7d7.m3u8"},
    {t:"Good To Me",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/good-to-me-3f94b7.m3u8"},{t:"Goodnight Baby",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/goodnight-baby-a86cfa.m3u8"},
    {t:"Hazy Bubble",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/02-hazy-bubble-3cbd41.m3u8"},{t:"Held You First",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/07-held-you-first-a78ab4.m3u8"},
    {t:"I Ain't Picking Up Your Shit No More",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/i-aint-picking-up-your-shit-no-more-d31d1e.m3u8"},
    {t:"I Didn't Die",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/02-i-didn-t-die-07f18f.m3u8"},{t:"I Rise",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/i-rise-bdff88.m3u8"},
    {t:"If Tears Could Call Heaven",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/11-if-tears-could-call-heaven-68d601.m3u8"},{t:"Invisible Woman",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/06-invisible-woman-5314dd.m3u8"},
    {t:"Just Peachy",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/just-peachy-256ee6.m3u8"},{t:"Keep Pushing Me",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/keep-pushing-me-1-2dd63d.m3u8"},
    {t:"Kick Your Ass",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/kick-your-ass-remastered-3bfd9b.m3u8"},{t:"Las Cruces Nights",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/08-las-cruces-nights-58eed3.m3u8"},
    {t:"Left My Heart In Santa Fe",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/15-left-my-heart-in-santa-fe-5744fe.m3u8"},{t:"Liar, Preacher Man",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/01-liar-preacher-man-21399a.m3u8"},
    {t:"Lightning Strikes",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/07-lightning-strikes-my-heart-fcdb95.m3u8"},
    {t:"Lost in Santa Fe",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/11-lost-in-santa-fe-c62bf5.m3u8"},{t:"Love Me Complicated",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/07-love-me-complicated-3e46e7.m3u8"},
    {t:"Luminarias",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/luminarias-5fa486.m3u8"},{t:"Luminaries",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/luminaries-remastered-ab9c5a.m3u8"},
    {t:"Lump of Coal",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/lump-of-coal-1c1b95.m3u8"},{t:"Mangroves & Moonlight",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/02-mangroves-moonlight-21ca96.m3u8"},
    {t:"Mi Hogar",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/mi-hogar-3754b6.m3u8"},{t:"My Bed Ain't Mine",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/my-bed-aint-mine-d0b281.m3u8"},
    {t:"Name Above All Names",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/name-above-all-names-7f6065.m3u8"},{t:"Never Let Go",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/12-never-let-go-d49d38.m3u8"},
    {t:"Not Enough Bottles",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/09-not-enough-bottles-871a27.m3u8"},{t:"Obsessed",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/obsessed-ddab28.m3u8"},
    {t:"One Night with the Devil",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/03-one-night-with-the-devil-c5619f.m3u8"},{t:"Only Gift I Need",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/the-only-gift-i-need-e4722c.m3u8"},
    {t:"Port Lavaca Paradise",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/08-port-lavaca-15dc8e.m3u8"},
    {t:"Puff Planet",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/puff-planet-1-04f1a9.m3u8"},{t:"Puppy Kisses",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/puppy-kisses-unleashed-mix-707602.m3u8"},
    {t:"Pussy Juice",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/pussy-pussy-pussy-juice-128-fcacf8.m3u8"},{t:"Rainbow",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/rainbow-b0bd92.m3u8"},
    {t:"Ride or Die",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/ride-or-die-fe67fe.m3u8"},{t:"Rock a Bye Baby",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/rock-a-bye-baby-0a2ddc.m3u8"},
    {t:"Rodeo Cowboy",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/05-rodeo-cowboy-18247d.m3u8"},{t:"Sand in Toes",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/14-sand-in-toes-e87080.m3u8"},
    {t:"Silence Is Your Fangs",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/02-silence-is-your-fangs-19b884.m3u8"},{t:"Sleep",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/08-sleep-4460a4.m3u8"},
    {t:"Slobbery Kiss",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/slobbery-kiss-819237.m3u8"},{t:"Smoke Me",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/04-smoke-me-b7e6b6.m3u8"},
    {t:"Smoky Mountain Snow",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/smoky-mountain-snow-901d69.m3u8"},{t:"Spurs",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/spurs-19180d.m3u8"},
    {t:"Stage 4 Liabetes",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/liabetes-remastered-1-e6615a.m3u8"},{t:"Still The Asshole",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/still-the-asshole-e341a0.m3u8"},
    {t:"Tangled",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/06-tangled-7dac2b.m3u8"},{t:"Tattoo In Albuquerque",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/tattoo-in-albuquerque-67b47e.m3u8"},
    {t:"Teardrops in My Coffee",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/01-teardrops-in-my-coffee-ef776d.m3u8"},{t:"The Reckoning",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/the-reckoning-e65864.m3u8"},
    {t:"This is Shame",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/this-is-shame-2-ab4caf.m3u8"},{t:"Tongue & Groove",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/tongue-groove-unleashed-album-v3-15a14e.m3u8"},
    {t:"Twinkle",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/twinkle-twinkle-little-bitch-128-6b4bc2.m3u8"},{t:"Uncontainable",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/08-uncontainable-148667.m3u8"},
    {t:"Undo the Spell",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/undo-the-spell-144e56.m3u8"},{t:"Villain",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/villian-add-vocal-vs1-0950f4.m3u8"},
    {t:"Woke Up Laughing",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/01-woke-up-laughing-2d5ae7.m3u8"},
    {t:"World Melts Away",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/14-world-melts-away-e84b96.m3u8"},{t:"Zero Rips Left",a:"https://pxcxtnabyydhbfbholvh.supabase.co/functions/v1/listen/zero-rips-left-d7f52a.m3u8"}
  ];

  var grid = document.getElementById('songGrid');
  songs.forEach(function(s) {
    var div = document.createElement('div');
    div.className = 'song-preview';

    var icon = document.createElement('div');
    icon.className = 'song-icon';
    icon.title = 'Preview';
    var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('fill', 'none');
    svg.setAttribute('stroke', '#ff2d7b');
    svg.setAttribute('stroke-width', '2');
    var poly = document.createElementNS('http://www.w3.org/2000/svg', 'polygon');
    poly.setAttribute('points', '5 3 19 12 5 21 5 3');
    svg.appendChild(poly);
    icon.appendChild(svg);

    var info = document.createElement('div');
    info.className = 'song-info';
    var name = document.createElement('div');
    name.className = 'song-name';
    name.textContent = s.t;
    info.appendChild(name);

    var addBtn = document.createElement('span');
    addBtn.className = 'song-add';
    addBtn.textContent = '+ Add';

    div.appendChild(icon);
    div.appendChild(info);
    div.appendChild(addBtn);

    icon.addEventListener('click', function(e) {
      e.stopPropagation();
      previewSong(div, s.a);
    });
    addBtn.addEventListener('click', function(e) {
      e.stopPropagation();
      toggleSelect(div, s.t);
    });
    div.addEventListener('click', function() { toggleSelect(div, s.t); });
    grid.appendChild(div);
  });
})();
