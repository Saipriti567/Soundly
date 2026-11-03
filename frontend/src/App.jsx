import { useState, useEffect } from 'react'
import {
  Home, Compass, Library, Heart, Search,
  Bell, Settings, Play, Pause, SkipBack, SkipForward,
  Volume2, Music2, Sparkles, Headphones, Plus,
  ArrowRight, Send, Disc3, LoaderCircle, X
} from 'lucide-react'

import {
  getAllSongs,
  getRecommendations
} from './services/api'

const tracks = [
  { id: 1, title: 'Midnight Dreams', artist: 'Luna Waves', genre: 'Chill Pop', color: 'from-purple-600 to-indigo-950', duration: '3:42' },
  { id: 2, title: 'Golden Hour', artist: 'The Weekenders', genre: 'Indie Pop', color: 'from-orange-500 to-pink-900', duration: '4:12' },
  { id: 3, title: 'Ocean Eyes', artist: 'Blue Horizon', genre: 'Dream Pop', color: 'from-cyan-500 to-blue-950', duration: '3:28' },
  { id: 4, title: 'Afterglow', artist: 'Nova Lane', genre: 'Electronic', color: 'from-pink-500 to-purple-950', duration: '3:56' },
]

function App() {
  const [activeNav, setActiveNav] = useState('Home')
  const [playing, setPlaying] = useState(false)
  const [currentTrack, setCurrentTrack] = useState(tracks[0])

  const [prompt, setPrompt] = useState('')
  const [messages, setMessages] = useState([])

  // Backend search and recommendation states
  const [allSongs, setAllSongs] = useState([])
  const [searchTerm, setSearchTerm] = useState('')
  const [suggestions, setSuggestions] = useState([])
  const [selectedSong, setSelectedSong] = useState(null)
  const [recommendations, setRecommendations] = useState([])
  const [loading, setLoading] = useState(false)
  const [apiError, setApiError] = useState('')
  const [songsLoading, setSongsLoading] = useState(true)

  // Fetch songs from FastAPI when the page loads
  useEffect(() => {
    async function loadSongs() {
      try {
        const data = await getAllSongs()
        setAllSongs(data.songs || [])
      } catch (error) {
        setApiError('Unable to connect to the music database.')
      } finally {
        setSongsLoading(false)
      }
    }

    loadSongs()
  }, [])

  // Search suggestions
  const handleSearchChange = (value) => {
    setSearchTerm(value)
    setApiError('')

    if (!value.trim()) {
      setSuggestions([])
      return
    }

    const filtered = allSongs
      .filter(song =>
        song.toLowerCase().includes(value.toLowerCase())
      )
      .slice(0, 6)

    setSuggestions(filtered)
  }

  // Get recommendations from backend
  const selectSong = async (songName) => {
    setSearchTerm(songName)
    setSuggestions([])
    setLoading(true)
    setApiError('')
    setSelectedSong(null)
    setRecommendations([])

    try {
      const data = await getRecommendations(songName)

      if (!data.selected_song) {
        throw new Error('Song not found')
      }

      setSelectedSong(data.selected_song)
      setRecommendations(data.recommendations || [])

    } catch (error) {
      setApiError('Could not get recommendations. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleSearchKeyDown = (e) => {
    if (e.key === 'Enter') {
      if (suggestions.length > 0) {
        selectSong(suggestions[0])
      } else if (searchTerm.trim()) {
        const exactMatch = allSongs.find(
          song => song.toLowerCase() === searchTerm.trim().toLowerCase()
        )

        if (exactMatch) {
          selectSong(exactMatch)
        } else {
          setApiError('Song not found. Please choose a song from the suggestions.')
        }
      }
    }

    if (e.key === 'Escape') {
      setSuggestions([])
    }
  }

  const playTrack = (track) => {
    setCurrentTrack({
      title: track.song_name || track.title,
      artist: track.artist,
      duration: '3:30'
    })
    setPlaying(true)
  }

  const [chatLoading, setChatLoading] = useState(false)
  const [chatError, setChatError] = useState('')


const sendMessage = async () => {
  const userMessage = prompt.trim()

  if (!userMessage || chatLoading) return

  // Save the previous conversation before adding the new message
  const previousHistory = messages.slice(-10)

  setMessages(prev => [
    ...prev,
    { role: 'user', text: userMessage }
  ])

  setPrompt('')
  setChatError('')
  setChatLoading(true)

  try {
    const response = await fetch('http://127.0.0.1:8000/ai/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        message: userMessage,
        history: previousHistory
      })
    })

    const data = await response.json()

    if (!response.ok) {
      throw new Error(data.detail || 'AI assistant is unavailable.')
    }

    setMessages(prev => [
      ...prev,
      { role: 'assistant', text: data.ai_response }
    ])

  } catch (error) {
    setChatError(
      error.message || 'Unable to connect to AI assistant.'
    )
  } finally {
    setChatLoading(false)
  }
}


  return (
    <div className="min-h-screen bg-[#0b0912] text-white flex flex-col lg:flex-row">

      {/* SIDEBAR */}
      <aside className="w-full lg:w-64 lg:min-h-screen bg-[#100d19] border-b lg:border-b-0 lg:border-r border-white/5 p-6 flex flex-col">

        <div className="flex items-center gap-3 mb-10">
          <div className="w-11 h-11 rounded-2xl bg-gradient-to-br from-purple-500 to-cyan-400 flex items-center justify-center shadow-lg shadow-purple-500/20">
            <Music2 size={23} />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight">
              soundly<span className="text-purple-400">.</span>
            </h1>
            <p className="text-[10px] text-gray-500 tracking-[3px] uppercase">
              Music meets intelligence
            </p>
          </div>
        </div>

        <p className="text-[10px] text-gray-500 font-semibold tracking-[2px] mb-4">
          MENU
        </p>

        <nav className="space-y-2">
          {[
            { name: 'Home', icon: Home },
            { name: 'Discover', icon: Compass },
            { name: 'AI Assistant', icon: Sparkles },
            { name: 'My Library', icon: Library },
            { name: 'Favourites', icon: Heart },
          ].map(({ name, icon: Icon }) => (
            <button
              key={name}
              onClick={() => setActiveNav(name)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl text-sm transition ${
                activeNav === name
                  ? 'bg-purple-500/15 text-purple-300 border border-purple-400/10'
                  : 'text-gray-400 hover:bg-white/5 hover:text-white'
              }`}
            >
              <Icon size={18} />
              {name}
            </button>
          ))}
        </nav>

        <div className="mt-10">
          <p className="text-[10px] text-gray-500 font-semibold tracking-[2px] mb-4">
            YOUR PLAYLISTS
          </p>

          {['Daily Mix', 'Late Night Vibes', 'Focus Mode'].map((name) => (
            <button
              key={name}
              className="w-full text-left px-4 py-3 text-sm text-gray-400 hover:text-white transition"
            >
              <span className="text-purple-400 mr-3">♫</span>
              {name}
            </button>
          ))}

          <button className="px-4 py-3 text-sm text-gray-500 flex items-center gap-2 hover:text-purple-300">
            <Plus size={16} /> Create playlist
          </button>
        </div>

        <div className="mt-auto pt-8 hidden lg:block">
          <div className="rounded-2xl bg-gradient-to-br from-purple-900/60 to-[#171224] p-4 border border-purple-500/10">
            <Sparkles className="text-purple-300 mb-3" size={22} />
            <p className="font-semibold text-sm">Your music, your mood.</p>
            <p className="text-xs text-gray-400 mt-2 leading-5">
              Let AI discover your next favourite song.
            </p>
            <button
              onClick={() => setActiveNav('AI Assistant')}
              className="mt-4 text-xs text-purple-300 flex items-center gap-2"
            >
              Try AI Assistant <ArrowRight size={14} />
            </button>
          </div>
        </div>
      </aside>

      {/* MAIN CONTENT */}
      <main className="flex-1 min-w-0 pb-32">

        {/* HEADER AND SEARCH */}
        <header className="sticky top-0 z-20 bg-[#0b0912]/90 backdrop-blur-xl px-5 md:px-10 py-5 flex items-center justify-between border-b border-white/5">

          <div className="relative w-full max-w-md">
            <Search
              className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-500"
              size={18}
            />

            <input
              value={searchTerm}
              onChange={(e) => handleSearchChange(e.target.value)}
              onKeyDown={handleSearchKeyDown}
              onFocus={() => {
                if (searchTerm.trim()) handleSearchChange(searchTerm)
              }}
              placeholder="Search songs from our database..."
              className="w-full bg-[#171321] border border-white/5 rounded-full py-3 pl-11 pr-10 text-sm outline-none focus:border-purple-500/50 placeholder:text-gray-600"
            />

            {searchTerm && (
              <button
                onClick={() => {
                  setSearchTerm('')
                  setSuggestions([])
                  setSelectedSong(null)
                  setRecommendations([])
                  setApiError('')
                }}
                className="absolute right-4 top-1/2 -translate-y-1/2 text-gray-500 hover:text-white"
              >
                <X size={16} />
              </button>
            )}

            {suggestions.length > 0 && (
              <div className="absolute top-full left-0 right-0 mt-2 bg-[#191525] border border-white/10 rounded-xl overflow-hidden shadow-2xl z-50">
                {suggestions.map((song, index) => (
                  <button
                    key={`${song}-${index}`}
                    onClick={() => selectSong(song)}
                    className="w-full text-left px-4 py-3 text-sm text-gray-300 hover:bg-purple-500/20 hover:text-white border-b border-white/5 last:border-0"
                  >
                    <Music2 size={15} className="inline mr-3 text-purple-400" />
                    {song}
                  </button>
                ))}
              </div>
            )}
          </div>

          <div className="flex items-center gap-4 ml-4">
            <button className="text-gray-400 hover:text-white">
              <Bell size={19} />
            </button>
            <div className="w-9 h-9 rounded-full bg-gradient-to-br from-purple-500 to-cyan-500 flex items-center justify-center text-sm font-bold">
              S
            </div>
          </div>
        </header>

        <div className="px-5 md:px-10 py-8 max-w-7xl mx-auto">

          {/* INTRO */}
          <div className="mb-8">
            <p className="text-gray-400 text-sm">MONDAY • MUSIC DISCOVERY</p>
            <h2 className="text-3xl md:text-4xl font-bold mt-2">
              Good music, <span className="text-purple-400">better moods.</span>
            </h2>
            <p className="text-gray-500 mt-2 text-sm">
              Discover music that understands you.
            </p>
          </div>

          {/* HERO */}
          <section className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-[#48218a] via-[#29205d] to-[#102b46] p-7 md:p-10 min-h-[260px] flex items-center">

            <div className="absolute w-64 h-64 bg-purple-400/20 blur-[90px] rounded-full right-10 top-0" />

            <div className="relative z-10 max-w-xl">
              <div className="inline-flex items-center gap-2 rounded-full bg-white/10 border border-white/10 px-3 py-1.5 text-xs text-purple-100">
                <Sparkles size={13} /> AI-POWERED MUSIC DISCOVERY
              </div>

              <h2 className="text-3xl md:text-4xl font-bold leading-tight mt-5">
                Find the music<br />that feels like <span className="text-cyan-200">you.</span>
              </h2>

              <p className="text-purple-100/70 text-sm mt-3 max-w-md">
                Search your favourite songs and discover similar music using intelligent recommendations.
              </p>

              <button
                onClick={() => document.querySelector('input[placeholder^="Search songs"]')?.focus()}
                className="mt-6 bg-white text-purple-950 rounded-xl px-5 py-3 text-sm font-bold flex items-center gap-2 hover:bg-purple-100 transition"
              >
                <Search size={16} /> Search music <ArrowRight size={16} />
              </button>
            </div>

            <div className="hidden md:flex absolute right-12 top-1/2 -translate-y-1/2 items-center justify-center">
              <div className="w-48 h-48 rounded-full border border-white/10 flex items-center justify-center">
                <div className="w-36 h-36 rounded-full border border-white/20 flex items-center justify-center">
                  <div className="w-24 h-24 rounded-full bg-gradient-to-br from-purple-300 to-cyan-400 flex items-center justify-center shadow-2xl shadow-purple-500/40">
                    <Disc3 size={54} className="text-purple-950" />
                  </div>
                </div>
              </div>
            </div>
          </section>

          {/* API STATUS */}
          <div className="mt-5 text-xs text-gray-500 flex items-center gap-2">
            <span className={`w-2 h-2 rounded-full ${songsLoading ? 'bg-yellow-400' : allSongs.length ? 'bg-green-400' : 'bg-red-400'}`} />
            {songsLoading
              ? 'Connecting to music database...'
              : allSongs.length
                ? `${allSongs.length.toLocaleString()} songs available in the database`
                : 'Music database connection unavailable'}
          </div>

          {/* ERROR */}
          {apiError && (
            <div className="mt-5 bg-red-500/10 border border-red-500/20 text-red-300 rounded-xl p-4 text-sm">
              {apiError}
            </div>
          )}

          {/* LOADING */}
          {loading && (
            <div className="mt-8 flex items-center justify-center gap-3 text-purple-300 py-8">
              <LoaderCircle className="animate-spin" size={22} />
              Finding songs similar to your selection...
            </div>
          )}

          {/* SELECTED SONG */}
          {selectedSong && !loading && (
            <section className="mt-9">
              <p className="text-xs text-purple-400 tracking-widest font-semibold">
                YOUR SELECTED SONG
              </p>

              <div className="mt-4 flex flex-col sm:flex-row gap-5 bg-[#171321] border border-purple-500/20 rounded-2xl p-5">
                {selectedSong.thumbnail ? (
                  <img
                    src={selectedSong.thumbnail}
                    alt={selectedSong.song_name}
                    className="w-full sm:w-36 h-36 object-cover rounded-xl"
                  />
                ) : (
                  <div className="w-36 h-36 shrink-0 rounded-xl bg-gradient-to-br from-purple-600 to-cyan-700 flex items-center justify-center">
                    <Music2 size={45} />
                  </div>
                )}

                <div className="flex-1 min-w-0 self-center">
                  <h2 className="text-xl md:text-2xl font-bold">
                    {selectedSong.song_name}
                  </h2>
                  <p className="text-gray-400 mt-2">{selectedSong.artist}</p>
                  <p className="text-gray-500 text-sm mt-1">{selectedSong.album}</p>
                  <span className="inline-block mt-3 text-xs text-purple-300 bg-purple-500/10 rounded-full px-3 py-1">
                    {selectedSong.genre}
                  </span>
                </div>
              </div>
            </section>
          )}

          {/* RECOMMENDATIONS */}
          {recommendations.length > 0 && !loading && (
            <section className="mt-9">
              <div className="mb-5">
                <p className="text-xs text-purple-400 tracking-widest font-semibold">
                  POWERED BY YOUR ML MODEL
                </p>
                <h2 className="text-xl md:text-2xl font-bold mt-1">
                  Songs you might love
                </h2>
                <p className="text-gray-500 text-sm mt-1">
                  Recommendations based on song similarity.
                </p>
              </div>

              <div className="grid grid-cols-2 xl:grid-cols-4 gap-4">
                {recommendations.map((song, index) => (
                  <div
                    key={`${song.song_name}-${index}`}
                    className="group bg-[#15121f] border border-white/5 rounded-2xl p-3 hover:border-purple-500/30 transition"
                  >
                    <div className="aspect-square rounded-xl bg-gradient-to-br from-purple-700 to-indigo-950 overflow-hidden relative">
                      {song.thumbnail ? (
                        <img
                          src={song.thumbnail}
                          alt={song.song_name}
                          className="w-full h-full object-cover"
                          loading="lazy"
                        />
                      ) : (
                        <div className="w-full h-full flex items-center justify-center">
                          <Disc3 size={65} className="text-white/60" />
                        </div>
                      )}

                      <button
                        onClick={() => playTrack(song)}
                        className="absolute bottom-3 right-3 w-10 h-10 bg-purple-500 rounded-full flex items-center justify-center shadow-xl opacity-100 md:opacity-0 md:group-hover:opacity-100 transition"
                      >
                        <Play size={17} fill="white" />
                      </button>
                    </div>

                    <h3 className="font-semibold text-sm mt-3 truncate">
                      {song.song_name}
                    </h3>
                    <p className="text-xs text-gray-500 mt-1 truncate">
                      {song.artist}
                    </p>

                    <div className="flex items-center justify-between mt-3 gap-2">
                      <span className="text-[10px] text-purple-300 bg-purple-500/10 rounded-full px-2 py-1 truncate">
                        {song.genre}
                      </span>
                      <span className="text-xs text-cyan-300 shrink-0">
                        {(song.similarity_score * 100).toFixed(1)}%
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}

          {/* AI ASSISTANT */}
          <section className="mt-9 rounded-2xl border border-purple-500/20 bg-gradient-to-br from-[#191329] to-[#11101b] p-5 md:p-7">

            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 rounded-xl bg-purple-500/20 flex items-center justify-center text-purple-300">
                <Sparkles size={20} />
              </div>

              <div>
                <h3 className="font-semibold">Your AI Music Assistant</h3>
                <p className="text-xs text-gray-500">
                  Your personal music discovery companion
                </p>
              </div>

              <span className="ml-auto text-[10px] bg-green-500/10 text-green-300 px-3 py-1 rounded-full">
                AI ACTIVE
              </span>
            </div>

            <div className="bg-[#0e0c16] rounded-xl p-4 mb-4 max-h-80 overflow-y-auto">
              {messages.length === 0 && (
                <div>
                  <p className="text-sm text-gray-300">
                    Hey! 🎧 I'm Soundly. Tell me what you're in the mood for today.
                  </p>
                  <p className="text-xs text-gray-500 mt-2">
                    Try: "Recommend peaceful songs for a rainy evening."
                  </p>
                </div>
              )}

              {messages.map((message, index) => (
                <div
                  key={index}
                  className={`mt-3 p-3 rounded-xl text-sm whitespace-pre-wrap ${
                    message.role === 'user'
                      ? 'bg-purple-500/15 text-purple-200 ml-6'
                      : 'bg-white/5 text-gray-200 mr-6'
                  }`}
                >
                  <p className="text-[10px] text-gray-500 mb-1">
                    {message.role === 'user' ? 'YOU' : 'SOUNDLY AI'}
                  </p>
                  {message.text}
                </div>
              ))}

              {chatLoading && (
                <div className="mt-3 flex items-center gap-2 text-purple-300 text-sm">
                  <LoaderCircle size={16} className="animate-spin" />
                  Soundly is thinking...
                </div>
              )}

              {chatError && (
                <p className="mt-3 text-sm text-red-400">
                  {chatError}
                </p>
              )}
            </div>

            <div className="flex gap-2">
              <input
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === 'Enter') {
                    e.preventDefault()
                    sendMessage()
                  }
                }}
                placeholder="Describe your mood, favourite artist or song..."
                className="min-w-0 flex-1 bg-[#0e0c16] border border-white/5 rounded-xl px-4 py-3 text-sm outline-none focus:border-purple-500/50 placeholder:text-gray-600"
              />

              <button
                onClick={sendMessage}
                disabled={chatLoading || !prompt.trim()}
                className="bg-purple-600 hover:bg-purple-500 disabled:opacity-40 px-4 rounded-xl transition"
              >
                <Send size={18} />
              </button>
            </div>
          </section>

          {/* TRENDING DEMO TRACKS */}
          {!selectedSong && (
            <section className="mt-10">
              <div className="flex items-end justify-between mb-5">
                <div>
                  <p className="text-xs text-purple-400 tracking-widest font-semibold">
                    CURATED FOR YOU
                  </p>
                  <h2 className="text-xl md:text-2xl font-bold mt-1">
                    Trending discoveries
                  </h2>
                </div>
                <button
                  onClick={() => document.querySelector('input[placeholder^="Search songs"]')?.focus()}
                  className="text-xs text-gray-400 hover:text-purple-300 flex items-center gap-1"
                >
                  Search songs <ArrowRight size={14} />
                </button>
              </div>

              <div className="grid grid-cols-2 xl:grid-cols-4 gap-4">
                {tracks.map((track) => (
                  <div
                    key={track.id}
                    className="group bg-[#15121f] border border-white/5 rounded-2xl p-3 hover:border-purple-500/30 transition"
                  >
                    <div className={`aspect-square rounded-xl bg-gradient-to-br ${track.color} flex items-center justify-center relative overflow-hidden`}>
                      <Disc3 size={65} className="text-white/60" />
                      <button
                        onClick={() => playTrack(track)}
                        className="absolute bottom-3 right-3 w-10 h-10 bg-purple-500 rounded-full flex items-center justify-center shadow-xl"
                      >
                        <Play size={17} fill="white" />
                      </button>
                    </div>
                    <h3 className="font-semibold text-sm mt-3 truncate">
                      {track.title}
                    </h3>
                    <p className="text-xs text-gray-500 mt-1 truncate">
                      {track.artist}
                    </p>
                    <div className="flex items-center justify-between mt-3">
                      <span className="text-[10px] text-purple-300 bg-purple-500/10 rounded-full px-2 py-1">
                        {track.genre}
                      </span>
                      <Heart size={16} className="text-gray-500" />
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}

          {/* QUICK MOODS */}
          <section className="mt-10 mb-6">
            <h2 className="text-xl font-bold mb-4">Explore by mood</h2>

            <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
              {[
                ['Happy vibes', 'from-amber-500 to-orange-700', '☀️'],
                ['Relax & unwind', 'from-cyan-600 to-blue-900', '🌊'],
                ['Deep focus', 'from-indigo-600 to-purple-900', '🌙'],
                ['Feel the energy', 'from-pink-600 to-red-900', '⚡'],
              ].map(([mood, color, emoji]) => (
                <button
                  key={mood}
                  onClick={() => {
                    setPrompt(`Recommend songs for ${mood.toLowerCase()}`)
                    setActiveNav('AI Assistant')
                  }}
                  className={`rounded-xl bg-gradient-to-r ${color} p-4 text-left hover:brightness-110 transition`}
                >
                  <span className="text-2xl">{emoji}</span>
                  <p className="font-semibold text-sm mt-3">{mood}</p>
                </button>
              ))}
            </div>
          </section>

        </div>
      </main>

      {/* BOTTOM MUSIC PLAYER */}
      <footer className="fixed bottom-0 left-0 right-0 z-30 bg-[#15121e]/95 backdrop-blur-xl border-t border-white/10 px-4 md:px-8 py-3">

        <div className="max-w-screen-2xl mx-auto flex items-center justify-between gap-4">

          <div className="flex items-center gap-3 min-w-0 w-1/3">
            <div className="w-11 h-11 shrink-0 rounded-lg bg-gradient-to-br from-purple-500 to-cyan-600 flex items-center justify-center">
              <Music2 size={21} />
            </div>

            <div className="min-w-0">
              <p className="text-sm font-semibold truncate">
                {currentTrack.title}
              </p>
              <p className="text-xs text-gray-500 truncate">
                {currentTrack.artist}
              </p>
            </div>

            <Heart size={16} className="hidden sm:block text-gray-500" />
          </div>

          <div className="flex flex-col items-center flex-1 max-w-md">
            <div className="flex items-center gap-5">
              <button className="text-gray-500 hover:text-white">
                <SkipBack size={18} />
              </button>

              <button
                onClick={() => setPlaying(!playing)}
                className="w-9 h-9 rounded-full bg-white text-black flex items-center justify-center hover:scale-105 transition"
              >
                {playing
                  ? <Pause size={17} fill="black" />
                  : <Play size={17} fill="black" />
                }
              </button>

              <button className="text-gray-500 hover:text-white">
                <SkipForward size={18} />
              </button>
            </div>

            <div className="hidden sm:flex items-center gap-3 w-full mt-2">
              <span className="text-[10px] text-gray-500">0:00</span>
              <div className="h-1 flex-1 bg-white/10 rounded-full overflow-hidden">
                <div className="h-full w-0 bg-purple-400 rounded-full" />
              </div>
              <span className="text-[10px] text-gray-500">
                {currentTrack.duration}
              </span>
            </div>
          </div>

          <div className="hidden md:flex items-center justify-end gap-3 w-1/3 text-gray-500">
            <Headphones size={17} />
            <Volume2 size={18} />
            <div className="w-20 h-1 bg-white/10 rounded-full">
              <div className="w-3/4 h-full bg-purple-400 rounded-full" />
            </div>
            <Settings size={17} />
          </div>

        </div>
      </footer>
    </div>
  )
}

export default App