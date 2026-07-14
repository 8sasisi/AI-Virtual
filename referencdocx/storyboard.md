

# AI Virtual Try-On System Storyboard

---

# Scene 1: Home Page

### Purpose

Welcome screen introducing the application.

### User Interface

```
----------------------------------------------------------
                     AI Virtual Try-On

      Experience Clothes Before You Buy

      [ Get Started ]

----------------------------------------------------------
```

### User Action

* Click **Get Started**

### System Response

* Navigate to Upload Page.

---

# Scene 2: Upload Model Image

### Purpose

Upload the person's image.

### UI

```
----------------------------------------------------------

Upload Model Image

+-----------------------------------------+
|                                         |
|        Drag & Drop Image                |
|                                         |
|      OR                                |
|     [ Choose Image ]                    |
|                                         |
+-----------------------------------------+

Supported:
JPG PNG WEBP

                     [ Continue ]

----------------------------------------------------------
```

### User Action

* Select model image.

### System Response

* Validate image.
* Store temporarily.
* Show preview.

---

# Scene 3: Preview Model

```
---------------------------------------

Model Preview

        (Model Image)

✓ Image uploaded successfully.

[ Replace ]
[ Continue ]

---------------------------------------
```

### User Action

Continue

---

# Scene 4: Upload Clothing

### Purpose

Upload the dress or garment.

```
------------------------------------------------

Upload Clothing

+--------------------------------+
|                                |
|       Drag Clothing Image      |
|                                |
|      [Choose Image]            |
|                                |
+--------------------------------+

Supported

PNG
JPG

Recommended:
Transparent Background

          Continue

------------------------------------------------
```

### User Action

Upload clothing.

### System Response

Preview clothing.

---

# Scene 5: Clothing Preview

```
------------------------------------

Clothing Preview

      (Dress Image)

✓ Upload Successful

Replace

Continue

------------------------------------
```

---

# Scene 6: Choose Clothing Color

### Purpose

Customize garment color.

```
------------------------------------------------

Choose Color

Color Picker

○

Selected Color

Wine Red

OR

Type Color

____________________

Examples

Burgundy

Royal Blue

Navy Blue

Olive Green

Black

White

Generate

------------------------------------------------
```

### User Action

* Pick color
  OR
* Type color

Example

```
Burgundy
```

System converts it into RGB value.

---

# Scene 7: AI Processing

```
------------------------------------------------

Preparing Images...

✓ Detecting Human Body

✓ Removing Background

✓ Detecting Clothes

✓ Aligning Garment

✓ Applying Color

Generating...

██████████████ 80%

------------------------------------------------
```

User waits.

---

# Scene 8: AI Generates Result

```
------------------------------------------------

      Generated Preview

         (Final Image)

------------------------------------------------

Try Another Color

Download

Start Over

------------------------------------------------
```

System displays:

* Model wearing uploaded clothes.
* Selected color applied.

---

# Scene 9: Download Image

User clicks

```
Download
```

System downloads:

```
final_image.png
```

---

# Scene 10: History (Optional)

```
-----------------------------------------

Generation History

□ Today

Image 1

Image 2

Image 3

Download

Delete

-----------------------------------------
```

---

# Complete Storyboard Flow

```text
+-------------------+
|   Home Page       |
+---------+---------+
          |
          ▼
+-------------------+
| Upload Model      |
+---------+---------+
          |
          ▼
+-------------------+
| Model Preview     |
+---------+---------+
          |
          ▼
+-------------------+
| Upload Clothing   |
+---------+---------+
          |
          ▼
+-------------------+
| Clothing Preview  |
+---------+---------+
          |
          ▼
+-------------------+
| Select Color      |
| (Picker/Text)     |
+---------+---------+
          |
          ▼
+-------------------+
| AI Processing     |
+---------+---------+
          |
          ▼
+-------------------+
| Generated Result  |
+---------+---------+
          |
     +----+----+
     |         |
     ▼         ▼
Download   Try Another Color
     |
     ▼
+-------------------+
| End               |
+-------------------+
```

## AI Workflow Behind the Scenes

```text
User Uploads Model Image
            │
            ▼
User Uploads Clothing Image
            │
            ▼
Selects or Types Color
            │
            ▼
Image Validation
            │
            ▼
Human Body Detection
            │
            ▼
Garment Segmentation
            │
            ▼
Garment Alignment
            │
            ▼
Virtual Try-On
            │
            ▼
Apply Selected Color
            │
            ▼
AI Rendering
            │
            ▼
Generate Final Image
            │
            ▼
Display Preview
            │
            ▼
Download Image
```

