#!/usr/bin/env python3
"""Fix The West Wing episode metadata lines using reference data."""
import re
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent.parent
TWW = BASE / "14-专题/白宫风云/季评"

# Same reference data as tww_validate_metadata.py, plus S03E00
REF = {
    # Season 1
    "s01e01": {"title": "Pilot", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "1999-09-22"},
    "s01e02": {"title": "Post Hoc, Ergo Propter Hoc", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "1999-09-29"},
    "s01e03": {"title": "A Proportional Response", "director": "Marc Buckland", "writer": "Aaron Sorkin", "airdate": "1999-10-06"},
    "s01e04": {"title": "Five Votes Down", "director": "Michael Lehmann", "writer": "Teleplay: Aaron Sorkin; Story: Lawrence O'Donnell, Jr. and Patrick Caddell", "airdate": "1999-10-13"},
    "s01e05": {"title": "The Crackpots and These Women", "director": "Anthony Drazan", "writer": "Aaron Sorkin", "airdate": "1999-10-20"},
    "s01e06": {"title": "Mr. Willis of Ohio", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "1999-11-03"},
    "s01e07": {"title": "The State Dinner", "director": "Thomas Schlamme", "writer": "Aaron Sorkin & Paul Redford", "airdate": "1999-11-10"},
    "s01e08": {"title": "Enemies", "director": "Alan Taylor", "writer": "Teleplay: Ron Osborn & Jeff Reno; Story: Rick Cleveland, Lawrence O'Donnell, Jr. & Patrick Caddell", "airdate": "1999-11-17"},
    "s01e09": {"title": "The Short List", "director": "Bill D'Elia", "writer": "Teleplay: Aaron Sorkin & Patrick Caddell; Story: Aaron Sorkin & Dee Dee Myers", "airdate": "1999-11-24"},
    "s01e10": {"title": "In Excelsis Deo", "director": "Alex Graves", "writer": "Aaron Sorkin & Rick Cleveland", "airdate": "1999-12-15"},
    "s01e11": {"title": "Lord John Marbury", "director": "Kevin Rodney Sullivan", "writer": "Teleplay: Aaron Sorkin & Patrick Caddell; Story: Patrick Caddell & Lawrence O'Donnell, Jr.", "airdate": "2000-01-05"},
    "s01e12": {"title": "He Shall, from Time to Time", "director": "Arlene Sanford", "writer": "Aaron Sorkin", "airdate": "2000-01-12"},
    "s01e13": {"title": "Take Out the Trash Day", "director": "Ken Olin", "writer": "Aaron Sorkin", "airdate": "2000-01-26"},
    "s01e14": {"title": "Take This Sabbath Day", "director": "Thomas Schlamme", "writer": "Teleplay: Aaron Sorkin; Story: Lawrence O'Donnell, Jr. & Paul Redford and Aaron Sorkin", "airdate": "2000-02-09"},
    "s01e15": {"title": "Celestial Navigation", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Dee Dee Myers & Lawrence O'Donnell, Jr.", "airdate": "2000-02-16"},
    "s01e16": {"title": "20 Hours in L.A.", "director": "Alan Taylor", "writer": "Aaron Sorkin", "airdate": "2000-02-23"},
    "s01e17": {"title": "The White House Pro-Am", "director": "Ken Olin", "writer": "Lawrence O'Donnell, Jr. & Paul Redford and Aaron Sorkin", "airdate": "2000-03-22"},
    "s01e18": {"title": "Six Meetings Before Lunch", "director": "Clark Johnson", "writer": "Aaron Sorkin", "airdate": "2000-04-05"},
    "s01e19": {"title": "Let Bartlet Be Bartlet", "director": "Laura Innes", "writer": "Teleplay: Aaron Sorkin; Story: Peter Parnell and Patrick Caddell", "airdate": "2000-04-26"},
    "s01e20": {"title": "Mandatory Minimums", "director": "Robert Berlinger", "writer": "Aaron Sorkin", "airdate": "2000-05-03"},
    "s01e21": {"title": "Lies, Damn Lies and Statistics", "director": "Don Scardino", "writer": "Aaron Sorkin", "airdate": "2000-05-10"},
    "s01e22": {"title": "What Kind of Day Has It Been", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2000-05-17"},

    # Season 2
    "s02e01": {"title": "In the Shadow of Two Gunmen (Part I)", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2000-10-04"},
    "s02e02": {"title": "In the Shadow of Two Gunmen (Part II)", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2000-10-04"},
    "s02e03": {"title": "The Midterms", "director": "Alex Graves", "writer": "Aaron Sorkin", "airdate": "2000-10-18"},
    "s02e04": {"title": "In This White House", "director": "Ken Olin", "writer": "Teleplay: Aaron Sorkin; Story: Peter Parnell & Allison Abner", "airdate": "2000-10-25"},
    "s02e05": {"title": "And It's Surely to Their Credit", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Kevin Falls & Laura Glasser", "airdate": "2000-11-01"},
    "s02e06": {"title": "The Lame Duck Congress", "director": "Jeremy Kagan", "writer": "Teleplay: Aaron Sorkin; Story: Lawrence O'Donnell, Jr.", "airdate": "2000-11-08"},
    "s02e07": {"title": "The Portland Trip", "director": "Paris Barclay", "writer": "Teleplay: Aaron Sorkin; Story: Paul Redford", "airdate": "2000-11-15"},
    "s02e08": {"title": "Shibboleth", "director": "Laura Innes", "writer": "Teleplay: Aaron Sorkin; Story: Patrick Caddell", "airdate": "2000-11-22"},
    "s02e09": {"title": "Galileo", "director": "Alex Graves", "writer": "Aaron Sorkin and Kevin Falls", "airdate": "2000-11-29"},
    "s02e10": {"title": "Noel", "director": "Thomas Schlamme", "writer": "Teleplay: Aaron Sorkin; Story: Peter Parnell", "airdate": "2000-12-20"},
    "s02e11": {"title": "The Leadership Breakfast", "director": "Scott Winant", "writer": "Teleplay: Aaron Sorkin; Story: Paul Redford", "airdate": "2001-01-10"},
    "s02e12": {"title": "The Drop-In", "director": "Lou Antonio", "writer": "Teleplay: Aaron Sorkin; Story: Lawrence O'Donnell, Jr.", "airdate": "2001-01-24"},
    "s02e13": {"title": "Bartlet's Third State of the Union", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Allison Abner & Dee Dee Myers", "airdate": "2001-02-07"},
    "s02e14": {"title": "The War at Home", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "2001-02-14"},
    "s02e15": {"title": "Ellie", "director": "Michael Engler", "writer": "Teleplay: Aaron Sorkin; Story: Kevin Falls & Laura Glasser", "airdate": "2001-02-21"},
    "s02e16": {"title": "Somebody's Going to Emergency, Somebody's Going to Jail", "director": "Jessica Yu", "writer": "Paul Redford & Aaron Sorkin", "airdate": "2001-02-28"},
    "s02e17": {"title": "The Stackhouse Filibuster", "director": "Bryan Gordon", "writer": "Teleplay: Aaron Sorkin; Story: Pete McCabe", "airdate": "2001-03-14"},
    "s02e18": {"title": "17 People", "director": "Alex Graves", "writer": "Aaron Sorkin", "airdate": "2001-04-04"},
    "s02e19": {"title": "Bad Moon Rising", "director": "Bill Johnson", "writer": "Teleplay: Aaron Sorkin; Story: Felicia Wilson", "airdate": "2001-04-25"},
    "s02e20": {"title": "The Fall's Gonna Kill You", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Patrick Caddell", "airdate": "2001-05-02"},
    "s02e21": {"title": "18th and Potomac", "director": "Robert Berlinger", "writer": "Teleplay: Aaron Sorkin; Story: Lawrence O'Donnell, Jr.", "airdate": "2001-05-09"},
    "s02e22": {"title": "Two Cathedrals", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2001-05-16"},

    # Season 3 (plus documentary special as s03e00)
    "s03e00": {"title": "Isaac and Ishmael", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "2001-10-03"},
    "s03e01": {"title": "Manchester (Part I)", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2001-10-10"},
    "s03e02": {"title": "Manchester (Part II)", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2001-10-17"},
    "s03e03": {"title": "Ways and Means", "director": "Alex Graves", "writer": "Teleplay: Aaron Sorkin; Story: Eli Attie & Gene Sperling", "airdate": "2001-10-24"},
    "s03e04": {"title": "On the Day Before", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Paul Redford & Nanda Chitre", "airdate": "2001-10-31"},
    "s03e05": {"title": "War Crimes", "director": "Alex Graves", "writer": "Teleplay: Aaron Sorkin; Story: Allison Abner", "airdate": "2001-11-07"},
    "s03e06": {"title": "Gone Quiet", "director": "Jon Hutman", "writer": "Teleplay: Aaron Sorkin; Story: Julia Dahl & Laura Glasser", "airdate": "2001-11-14"},
    "s03e07": {"title": "The Indians in the Lobby", "director": "Paris Barclay", "writer": "Teleplay: Allison Abner & Kevin Falls and Aaron Sorkin; Story: Allison Abner", "airdate": "2001-11-21"},
    "s03e08": {"title": "The Women of Qumar", "director": "Alex Graves", "writer": "Teleplay: Aaron Sorkin; Story: Felicia Wilson & Laura Glasser & Julia Dahl", "airdate": "2001-11-28"},
    "s03e09": {"title": "Bartlet for America", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2001-12-12"},
    "s03e10": {"title": "H. Con-172", "director": "Vincent Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Eli Attie", "airdate": "2002-01-09"},
    "s03e11": {"title": "100,000 Airplanes", "director": "David Nutter", "writer": "Aaron Sorkin", "airdate": "2002-01-16"},
    "s03e12": {"title": "The Two Bartlets", "director": "Alex Graves", "writer": "Teleplay: Kevin Falls and Aaron Sorkin; Story: Gene Sperling", "airdate": "2002-01-30"},
    "s03e13": {"title": "Night Five", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "2002-02-06"},
    "s03e14": {"title": "Hartsfield's Landing", "director": "Vincent Misiano", "writer": "Aaron Sorkin", "airdate": "2002-02-27"},
    "s03e15": {"title": "Dead Irish Writers", "director": "Alex Graves", "writer": "Teleplay: Aaron Sorkin; Story: Paul Redford", "airdate": "2002-03-06"},
    "s03e16": {"title": "The U.S. Poet Laureate", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Laura Glasser", "airdate": "2002-03-27"},
    "s03e17": {"title": "Stirred", "director": "Jeremy Kagan", "writer": "Teleplay: Aaron Sorkin & Eli Attie; Story: Dee Dee Myers", "airdate": "2002-04-03"},
    "s03e18": {"title": "Enemies Foreign and Domestic", "director": "Alex Graves", "writer": "Paul Redford and Aaron Sorkin", "airdate": "2002-05-01"},
    "s03e19": {"title": "The Black Vera Wang", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "2002-05-08"},
    "s03e20": {"title": "We Killed Yamamoto", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2002-05-15"},
    "s03e21": {"title": "Posse Comitatus", "director": "Alex Graves", "writer": "Aaron Sorkin", "airdate": "2002-05-22"},

    # Season 4
    "s04e01": {"title": "20 Hours in America (Part I)", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "2002-09-25"},
    "s04e02": {"title": "20 Hours in America (Part II)", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "2002-09-25"},
    "s04e03": {"title": "College Kids", "director": "Alex Graves", "writer": "Teleplay: Aaron Sorkin; Story: Debora Cahn and Mark Goffman", "airdate": "2002-10-02"},
    "s04e04": {"title": "The Red Mass", "director": "Vincent Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Eli Attie", "airdate": "2002-10-09"},
    "s04e05": {"title": "Debate Camp", "director": "Paris Barclay", "writer": "Teleplay: Aaron Sorkin; Story: William Sind & Michael Oates Palmer", "airdate": "2002-10-16"},
    "s04e06": {"title": "Game On", "director": "Alex Graves", "writer": "Aaron Sorkin & Paul Redford", "airdate": "2002-10-30"},
    "s04e07": {"title": "Election Night", "director": "Lesli Linka Glatter", "writer": "Teleplay: Aaron Sorkin; Story: David Gerken and David Handelman", "airdate": "2002-11-06"},
    "s04e08": {"title": "Process Stories", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Paula Yoo & Lauren Schmidt", "airdate": "2002-11-13"},
    "s04e09": {"title": "Swiss Diplomacy", "director": "Christopher Misiano", "writer": "Kevin Falls & Eli Attie", "airdate": "2002-11-20"},
    "s04e10": {"title": "Arctic Radar", "director": "John David Coles", "writer": "Teleplay: Aaron Sorkin; Story: Gene Sperling", "airdate": "2002-11-27"},
    "s04e11": {"title": "Holy Night", "director": "Thomas Schlamme", "writer": "Aaron Sorkin", "airdate": "2002-12-11"},
    "s04e12": {"title": "Guns Not Butter", "director": "Bill D'Elia", "writer": "Eli Attie & Kevin Falls and Aaron Sorkin", "airdate": "2003-01-08"},
    "s04e13": {"title": "The Long Goodbye", "director": "Alex Graves", "writer": "Jon Robin Baitz", "airdate": "2003-01-15"},
    "s04e14": {"title": "Inauguration: Part I", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Michael Oates Palmer & William Sind", "airdate": "2003-02-05"},
    "s04e15": {"title": "Inauguration: Over There", "director": "Lesli Linka Glatter", "writer": "Teleplay: Aaron Sorkin; Story: David Gerken & Gene Sperling", "airdate": "2003-02-12"},
    "s04e16": {"title": "The California 47th", "director": "Vincent Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Lauren Schmidt & Paula Yoo", "airdate": "2003-02-19"},
    "s04e17": {"title": "Red Haven's on Fire", "director": "Alex Graves", "writer": "Teleplay: Aaron Sorkin; Story: Mark Goffman & Debora Cahn", "airdate": "2003-02-26"},
    "s04e18": {"title": "Privateers", "director": "Alex Graves", "writer": "Teleplay: Paul Redford & Debora Cahn and Aaron Sorkin; Story: Paul Redford & Debora Cahn", "airdate": "2003-03-26"},
    "s04e19": {"title": "Angel Maintenance", "director": "Jessica Yu", "writer": "Teleplay: Eli Attie and Aaron Sorkin; Story: Eli Attie & Kevin Falls", "airdate": "2003-04-02"},
    "s04e20": {"title": "Evidence of Things Not Seen", "director": "Christopher Misiano", "writer": "Teleplay: Aaron Sorkin; Story: Eli Attie & David Handelman", "airdate": "2003-04-23"},
    "s04e21": {"title": "Life on Mars", "director": "John David Coles", "writer": "Teleplay: Aaron Sorkin; Story: Paul Redford & Dee Dee Myers", "airdate": "2003-04-30"},
    "s04e22": {"title": "Commencement", "director": "Alex Graves", "writer": "Aaron Sorkin", "airdate": "2003-05-07"},
    "s04e23": {"title": "Twenty Five", "director": "Christopher Misiano", "writer": "Aaron Sorkin", "airdate": "2003-05-14"},

    # Season 5
    "s05e01": {"title": "7A WF 83429", "director": "Alex Graves", "writer": "John Wells", "airdate": "2003-09-24"},
    "s05e02": {"title": "The Dogs of War", "director": "Christopher Misiano", "writer": "John Wells", "airdate": "2003-10-01"},
    "s05e03": {"title": "Jefferson Lives", "director": "Alex Graves", "writer": "Teleplay: Carol Flint; Story: Carol Flint & Debora Cahn", "airdate": "2003-10-08"},
    "s05e04": {"title": "Han", "director": "Christopher Misiano", "writer": "Teleplay: Peter Noah; Story: Peter Noah & Mark Goffman and Paula Yoo", "airdate": "2003-10-22"},
    "s05e05": {"title": "Constituency of One", "director": "Laura Innes", "writer": "Teleplay: Eli Attie; Story: Eli Attie and Michael Oates Palmer", "airdate": "2003-10-29"},
    "s05e06": {"title": "Disaster Relief", "director": "Lesli Linka Glatter", "writer": "Teleplay: Alexa Junge; Story: Alexa Junge & Lauren Schmidt", "airdate": "2003-11-05"},
    "s05e07": {"title": "Separation of Powers", "director": "Alex Graves", "writer": "Paul Redford", "airdate": "2003-11-12"},
    "s05e08": {"title": "Shutdown", "director": "Christopher Misiano", "writer": "Mark Goffman", "airdate": "2003-11-19"},
    "s05e09": {"title": "Abu el Banat", "director": "Lesli Linka Glatter", "writer": "Debora Cahn", "airdate": "2003-12-03"},
    "s05e10": {"title": "The Stormy Present", "director": "Alex Graves", "writer": "Teleplay: John Sacret Young; Story: John Sacret Young & Josh Singer", "airdate": "2004-01-07"},
    "s05e11": {"title": "The Benign Prerogative", "director": "Christopher Misiano", "writer": "Carol Flint", "airdate": "2004-01-14"},
    "s05e12": {"title": "Slow News Day", "director": "Julie Hébert", "writer": "Eli Attie", "airdate": "2004-02-04"},
    "s05e13": {"title": "The Warfare of Genghis Khan", "director": "Bill D'Elia", "writer": "Peter Noah", "airdate": "2004-02-11"},
    "s05e14": {"title": "An Khe", "director": "Alex Graves", "writer": "John Wells", "airdate": "2004-02-18"},
    "s05e15": {"title": "Full Disclosure", "director": "Lesli Linka Glatter", "writer": "Lawrence O'Donnell, Jr.", "airdate": "2004-02-25"},
    "s05e16": {"title": "Eppur Si Muove", "director": "Llewellyn Wells", "writer": "Alexa Junge", "airdate": "2004-03-03"},
    "s05e17": {"title": "The Supremes", "director": "Jessica Yu", "writer": "Debora Cahn", "airdate": "2004-03-24"},
    "s05e18": {"title": "Access", "director": "Alex Graves", "writer": "Lauren Schmidt", "airdate": "2004-03-31"},
    "s05e19": {"title": "Talking Points", "director": "Richard Schiff", "writer": "Eli Attie", "airdate": "2004-04-21"},
    "s05e20": {"title": "No Exit", "director": "Julie Hébert", "writer": "Teleplay: Carol Flint & Debora Cahn; Story: Carol Flint & Mark Goffman", "airdate": "2004-04-28"},
    "s05e21": {"title": "Gaza", "director": "Christopher Misiano", "writer": "Peter Noah", "airdate": "2004-05-12"},
    "s05e22": {"title": "Memorial Day", "director": "Christopher Misiano", "writer": "John Sacret Young & Josh Singer", "airdate": "2004-05-19"},

    # Season 6
    "s06e01": {"title": "NSF Thurmont", "director": "Alex Graves", "writer": "John Wells", "airdate": "2004-10-20"},
    "s06e02": {"title": "The Birnam Wood", "director": "Alex Graves", "writer": "John Wells", "airdate": "2004-10-27"},
    "s06e03": {"title": "Third-Day Story", "director": "Christopher Misiano", "writer": "Eli Attie", "airdate": "2004-11-03"},
    "s06e04": {"title": "Liftoff", "director": "Alex Graves", "writer": "Debora Cahn", "airdate": "2004-11-10"},
    "s06e05": {"title": "The Hubbert Peak", "director": "Julie Hébert", "writer": "Peter Noah", "airdate": "2004-11-17"},
    "s06e06": {"title": "The Dover Test", "director": "Laura Innes", "writer": "Carol Flint", "airdate": "2004-11-24"},
    "s06e07": {"title": "A Change Is Gonna Come", "director": "Vincent Misiano", "writer": "Teleplay: John Sacret Young & Josh Singer; Story: John Sacret Young", "airdate": "2004-12-01"},
    "s06e08": {"title": "In the Room", "director": "Alex Graves", "writer": "Lawrence O'Donnell, Jr.", "airdate": "2004-12-08"},
    "s06e09": {"title": "Impact Winter", "director": "Lesli Linka Glatter", "writer": "Debora Cahn", "airdate": "2004-12-15"},
    "s06e10": {"title": "Faith Based Initiative", "director": "Christopher Misiano", "writer": "Bradley Whitford", "airdate": "2005-01-05"},
    "s06e11": {"title": "Opposition Research", "director": "Christopher Misiano", "writer": "Eli Attie", "airdate": "2005-01-12"},
    "s06e12": {"title": "365 Days", "director": "Andrew Bernstein", "writer": "Mark Goffman", "airdate": "2005-01-19"},
    "s06e13": {"title": "King Corn", "director": "Alex Graves", "writer": "John Wells", "airdate": "2005-01-26"},
    "s06e14": {"title": "The Wake Up Call", "director": "Laura Innes", "writer": "Josh Singer", "airdate": "2005-02-09"},
    "s06e15": {"title": "Freedonia", "director": "Christopher Misiano", "writer": "Eli Attie", "airdate": "2005-02-16"},
    "s06e16": {"title": "Drought Conditions", "director": "Alex Graves", "writer": "Debora Cahn", "airdate": "2005-02-23"},
    "s06e17": {"title": "A Good Day", "director": "Richard Schiff", "writer": "Carol Flint", "airdate": "2005-03-02"},
    "s06e18": {"title": "La Palabra", "director": "Jason Ensler", "writer": "Eli Attie", "airdate": "2005-03-09"},
    "s06e19": {"title": "Ninety Miles Away", "director": "Rod Holcomb", "writer": "John Sacret Young", "airdate": "2005-03-16"},
    "s06e20": {"title": "In God We Trust", "director": "Christopher Misiano", "writer": "Lawrence O'Donnell, Jr.", "airdate": "2005-03-23"},
    "s06e21": {"title": "Things Fall Apart", "director": "Nelson McCormick", "writer": "Peter Noah", "airdate": "2005-03-30"},
    "s06e22": {"title": "2162 Votes", "director": "Alex Graves", "writer": "John Wells", "airdate": "2005-04-06"},

    # Season 7
    "s07e01": {"title": "The Ticket", "director": "Christopher Misiano", "writer": "Debora Cahn", "airdate": "2005-09-25"},
    "s07e02": {"title": "The Mommy Problem", "director": "Alex Graves", "writer": "Eli Attie", "airdate": "2005-10-02"},
    "s07e03": {"title": "Message of the Week", "director": "Christopher Misiano", "writer": "Lawrence O'Donnell, Jr.", "airdate": "2005-10-09"},
    "s07e04": {"title": "Mr. Frost", "director": "Andrew Bernstein", "writer": "Alex Graves", "airdate": "2005-10-16"},
    "s07e05": {"title": "Here Today", "director": "Alex Graves", "writer": "Peter Noah", "airdate": "2005-10-23"},
    "s07e06": {"title": "The Al Smith Dinner", "director": "Lesli Linka Glatter", "writer": "Eli Attie", "airdate": "2005-10-30"},
    "s07e07": {"title": "The Debate", "director": "Alex Graves", "writer": "Lawrence O'Donnell, Jr.", "airdate": "2005-11-06"},
    "s07e08": {"title": "Undecideds", "director": "Christopher Misiano", "writer": "Debora Cahn", "airdate": "2005-12-04"},
    "s07e09": {"title": "The Wedding", "director": "Max Mayer", "writer": "Josh Singer", "airdate": "2005-12-11"},
    "s07e10": {"title": "Running Mates", "director": "Paul McCrane", "writer": "Peter Noah", "airdate": "2006-01-08"},
    "s07e11": {"title": "Internal Displacement", "director": "Andrew Bernstein", "writer": "Bradley Whitford", "airdate": "2006-01-15"},
    "s07e12": {"title": "Duck and Cover", "director": "Christopher Misiano", "writer": "Eli Attie", "airdate": "2006-01-22"},
    "s07e13": {"title": "The Cold", "director": "Alex Graves", "writer": "Teleplay: Debora Cahn; Story: Debora Cahn & Lauren Schmidt", "airdate": "2006-03-12"},
    "s07e14": {"title": "Two Weeks Out", "director": "Laura Innes", "writer": "Lawrence O'Donnell, Jr.", "airdate": "2006-03-19"},
    "s07e15": {"title": "Welcome to Wherever You Are", "director": "Matia Karrell", "writer": "Josh Singer", "airdate": "2006-03-26"},
    "s07e16": {"title": "Election Day Part I", "director": "Mimi Leder", "writer": "Lauren Schmidt", "airdate": "2006-04-02"},
    "s07e17": {"title": "Election Day Part II", "director": "Christopher Misiano", "writer": "Eli Attie & John Wells", "airdate": "2006-04-09"},
    "s07e18": {"title": "Requiem", "director": "Steve Shill", "writer": "Eli Attie, Debora Cahn & John Wells", "airdate": "2006-04-16"},
    "s07e19": {"title": "Transition", "director": "Nelson McCormick", "writer": "Peter Noah", "airdate": "2006-04-23"},
    "s07e20": {"title": "The Last Hurrah", "director": "Tim Matheson", "writer": "Lawrence O'Donnell, Jr.", "airdate": "2006-04-30"},
    "s07e21": {"title": "Institutional Memory", "director": "Lesli Linka Glatter", "writer": "Debora Cahn", "airdate": "2006-05-07"},
    "s07e22": {"title": "Tomorrow", "director": "Christopher Misiano", "writer": "John Wells", "airdate": "2006-05-14"},
}


def build_writer_line(writer_ref):
    tele = re.search(r"Teleplay:\s*([^;]+?)(?:;|$)", writer_ref, re.IGNORECASE)
    story = re.search(r"Story:\s*([^;]+?)(?:;|$)", writer_ref, re.IGNORECASE)
    if tele and story:
        return f"{tele.group(1).strip()}（剧本）｜{story.group(1).strip()}（故事）"
    if tele:
        return f"{tele.group(1).strip()}（剧本）"
    if story:
        return f"{story.group(1).strip()}（故事）"
    return writer_ref.strip()


def format_airdate(iso_date):
    y, m, d = iso_date.split("-")
    return f"{int(y)}年{int(m)}月{int(d)}日"


def find_meta_line_idx(lines):
    for i, line in enumerate(lines[:10], start=0):
        if "导演" in line and ("编剧" in line or "故事" in line or "剧本" in line) and "首播" in line:
            return i
    return None


def fix_file(path, ref, changes):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Update H1 title if needed (normalize punctuation differences)
    h1_match = re.match(r"^(#\s+S\d{2}E\d{2}\s+·\s+)(.+)$", lines[0])
    if h1_match:
        current_title = h1_match.group(2).strip()
        ref_title = ref["title"]
        # Normalize for comparison
        norm_current = current_title.replace("…", "").replace("?", "").replace("Noël", "Noel").strip()
        norm_ref = ref_title.replace("…", "").replace("?", "").strip()
        if norm_current.lower() != norm_ref.lower():
            lines[0] = f"# {path.stem[:6].upper()} · {ref_title}"
            changes.append(f"{path}: H1 '{current_title}' -> '{ref_title}'")

    meta_idx = find_meta_line_idx(lines)
    if meta_idx is None:
        changes.append(f"{path}: NO METADATA LINE FOUND")
        return

    writer_part = build_writer_line(ref["writer"])
    new_meta = f"**编剧**：{writer_part}｜**导演**：{ref['director']}｜**首播**：{format_airdate(ref['airdate'])}"
    old_meta = lines[meta_idx]
    if old_meta != new_meta:
        lines[meta_idx] = new_meta
        changes.append(f"{path}: metadata updated")

    path.write_text("\n".join(lines) + ("\n" if text.endswith("\n") else ""), encoding="utf-8")


def main():
    changes = []
    files = sorted(TWW.glob("season-*/s*.md"))
    for path in files:
        ep_id = path.stem[:6].lower()
        ref = REF.get(ep_id)
        if not ref:
            changes.append(f"{path}: NO REFERENCE DATA")
            continue
        fix_file(path, ref, changes)

    print(f"Processed {len(files)} files. {len([c for c in changes if 'updated' in c or '->' in c])} modified.")
    report_path = BASE / "scripts/reports/tww_fix_metadata_report.json"
    report_path.write_text(json.dumps(changes, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Report saved to {report_path}")


if __name__ == "__main__":
    main()
