// this is where the application state lives here

// toggle navigation mode or typing mode
// normal = use navigation with arrow key
// typing mode -> write prompt or used slash command
pub enum InputMode {
    Normal,
    Typing,
}

// define Type for sidebar stete
// selected: index currently select in sidebar
// items: sidebar  menus items
// should_quite: determines whether app should quite or not
// input mode: current keyboard interaction mode
// cursor_position: cursor position inside input prompt
pub struct AppState {
    pub selected: usize,
    pub items: Vec<&'static str>,
    pub should_quit: bool,
    pub input_mode: InputMode,
    pub input: String,
    pub cursor_position: usize,
}

// define method associated with type
impl AppState{
    
    // constructor
    pub fn new() -> Self {
        Self {
            selected: 0,
            items : vec![
                "Endpoints",
                "Test Case Library",
                "History",
                "Environment",
                "Help",
            ],
            should_quit: false,
            input_mode: InputMode::Normal,
            input: String::new(),
            cursor_position: 0,
        }
    }

    // insert new character while typing
    pub fn enter_char(&mut self, new_char: char){
        let index = self.byte_index();
        self.input.insert(index, new_char);
        self.move_cursor_right();
    }
    
    // delete character while typing
    pub fn delete_char(&mut self){
        if self.cursor_position != 0 {
            let currect_index = self.cursor_position;
            let from_left_to_current_index = currect_index - 1;

            let before_char_to_delete = self.input.chars().take(from_left_to_current_index);
            let after_char_to_delete = self.input.chars().skip(currect_index);

            self.input = before_char_to_delete.chain(after_char_to_delete).collect();
            self.move_cursor_left();
        }
    }

    // move cursor to left after delete character
    pub fn move_cursor_left(&mut self){
        let cursor_moved_left = self.cursor_position.saturating_sub(1);
        self.cursor_position = self.clamp_cursor(cursor_moved_left);
    }

    // move cursor to right after insert new character
    pub fn move_cursor_right(&mut self){
        let cursor_moved_right =  self.cursor_position.saturating_add(1);
        self.cursor_position = self.clamp_cursor(cursor_moved_right);
    }

    // track cursor position
    fn clamp_cursor(&self, new_cursor_position: usize) -> usize {
        new_cursor_position.clamp(0, self.input.chars().count())
    }

    fn byte_index(&self) -> usize {
        self.input
            .char_indices()
            .map(|(i, _)| i)
            .nth(self.cursor_position)
            .unwrap_or(self.input.len())
    }

    // navigate seleted menu up or down
    pub fn next(&mut self){
        if self.selected < self.items.len() - 1 {
            self.selected += 1;
        }
    }

    pub fn prev(&mut self){
        if self.selected > 0 {
            self.selected -= 1;
        }
    }

    // termiate app
    pub fn quit(&mut self){
        self.should_quit = true;
    }
}