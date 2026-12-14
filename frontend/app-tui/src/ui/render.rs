// UI rendering layer for the Ratatui
use crate::controller::AppState;
use crate::ui::components::{render_input_box, render_header, render_detail};
// Ratatui components used to construct your interface
use:: ratatui::{
    layout::{Constraint, Direction, Layout},
    style::{Color, Style},
    widgets::{Block, Borders, List, ListItem, Paragraph},
    Frame,
};

pub fn render(frame: &mut Frame, state: &AppState){
    // create a box with border four side
    let outer_block = Block::default().borders(Borders::ALL);
    // cal the inner areas
    let inner_area = outer_block.inner(frame.area());
    // draws the box into termimal ui
    frame.render_widget(outer_block, frame.area());

    // split inner area into vertical block
    let main_layout = Layout::default()
        .direction(Direction::Vertical)
        .constraints([
            Constraint::Length(5), // block 0: heigh 5 row
            Constraint::Min(1), // block 1: min heigh 1 row
            Constraint::Length(3), // block: 2 heigh 2 row
        ])
        .split(inner_area);

    // header block
    // draws ui for header into block 0 
    render_header(frame, main_layout[0]); 

    // footer block
    // draw ui for footer into block 2
    render_input_box(frame, main_layout[2], state);

    // split body content into 2 piece
    let content_layout = Layout::default()
        .direction(Direction::Horizontal)
            .constraints([
                Constraint::Percentage(25), // block 0: sidebar
                Constraint::Percentage(75), // block 1: details
            ])
            .split(main_layout[1]);
    
    // split sidebar into 2 piece
    let sidebar_layout = Layout::default()
        .direction(Direction::Vertical)
            .constraints([
                Constraint::Percentage(80),
                Constraint::Percentage(20)
            ])
            .split(content_layout[0]);
    
    // draws selected menu in sidebar
    let list_items: Vec<ListItem> = state
        .items
        .iter()
        .enumerate()
        .map(|(i, item)| {
            if i == state.selected {
                ListItem::new(format!("➜   {}", item)).style(Style::default().fg(Color::Cyan).bold())
            } else {
                ListItem::new(format!("    {}", item)).style(Style::default().fg(Color::DarkGray))
            }
        })
        .collect();

    // sidebar
    // sidebar menu list 
    let sidebar_menu = List::new(list_items)
        .block(Block::default().borders(Borders::RIGHT));
    frame.render_widget(sidebar_menu, sidebar_layout[0]);

    // sidebar navigation hint
    let sidebar_nav_hint = Paragraph::new("\n   [↑↓] Navigate     [q] Quit")
        .block(Block::default().borders(Borders::RIGHT));
    frame.render_widget(sidebar_nav_hint, sidebar_layout[1]);
    
    // detail render
    render_detail(frame, content_layout[1], state.selected);

}