## 0.1.16 (unreleased)

### New
- Load sample character now zooms in on the sample character.
- After an export, "Open export folder" appears under the Export button.
- Several parts selected? One button joins them into one watertight copy. Your own parts stay in the file, hidden.
- While a joint is being cut, the panel now says that Blender is working.

### Fixed
- Place joint now cuts the part under the 3D cursor, even if another part, the skeleton or the face is selected.
- If the 3D cursor is not on your model, Place joint now tells you so. Before, it said "Too thin here".
- If your mesh is not watertight, Place joint now shows the Make watertight button in the panel, under 1 Place.
- If Place joint refuses a spot, the reason now stays in the panel. Before, it was gone after a few seconds.
- A figure of loose parts that is 1.7 m tall in Blender now gets the Convert to mm button. Before, it could be cut at that size.

### Changed
- The shape of the joints, the fit and the export files are the same as in 0.1.15.
