## Technologies to Use

| Component      | Technology                                 |
| -------------- | ------------------------------------------ |
| Frontend       | Next.js 16 + React 19 + TypeScript         |
| Styling        | Tailwind CSS + shadcn/ui                   |
| Backend        | Django 6 + Django REST Framework           |
| Database       | PostgreSQL                                 |
| AI Model       | IDM-VTON au FLUX Kontext                   |
| Segmentation   | SAM 2 (Segment Anything)                   |
| Color Editing  | FLUX Kontext / Stable Diffusion Inpainting |
| Storage        | Cloudinary au AWS S3                       |
| Authentication | JWT                                        |


# CHAPTER 3: METHODOLOGY

## 3.1 Research Methodology

Mradi huu utatumia **Design Science Research (DSR)** kwa sababu lengo lake ni kubuni na kutengeneza mfumo mpya unaotatua tatizo la kujaribu nguo kwa njia ya AI.

Mradi utafuata hatua zifuatazo:

### Step 1: Requirement Gathering

Mahitaji yatakusanywa kutoka kwa:

* Online clothing stores
* Fashion designers
* Customers
* Existing Virtual Try-On systems

Mahitaji muhimu ni:

* Upload Model Image
* Upload Clothing Image
* Select Clothing Color
* AI Virtual Try-On
* Download Generated Image

---

### Step 2: System Design

Mfumo utagawanywa katika sehemu zifuatazo:

* Frontend
* Backend API
* AI Processing Module
* Image Storage
* Database

---

### Step 3: System Development

Development itafanyika kwa kutumia Agile methodology.

Sprint 1

* User Authentication
* Upload Images

Sprint 2

* AI Image Processing

Sprint 3

* Color Customization

Sprint 4

* Download Images
* Testing

---

### Step 4: AI Image Processing

AI itafanya hatua zifuatazo:

1. Receive Model Image
2. Receive Clothing Image
3. Remove Clothing Background
4. Detect Human Body
5. Align Garment
6. Dress Model
7. Apply Selected Color
8. Generate Final Image

---

### Step 5: Testing

Testing itajumuisha:

* Unit Testing
* Integration Testing
* User Acceptance Testing (UAT)
* Performance Testing

---

# 3.2 Development Methodology

Mradi utatumia **Agile Software Development Methodology**.

```
Planning
      ↓
Requirement Analysis
      ↓
Design
      ↓
Development
      ↓
Testing
      ↓
Deployment
      ↓
Maintenance
```
<!-- 
Faida za Agile:

* Rahisi kurekebisha mfumo
* Continuous improvement
* User feedback
* Faster development

--- -->

# SYSTEM ARCHITECTURE

Mfumo utakuwa na architecture ya **Client–Server AI Architecture**.

```
                     +----------------------+
                     |      User            |
                     +----------+-----------+
                                |
                                |
                         Upload Images
                                |
                                ▼
                   +-----------------------+
                   |     Next.js Frontend  |
                   +-----------+-----------+
                               |
                     REST API Request
                               |
                               ▼
                +----------------------------+
                | Django REST API Backend     |
                +-------------+--------------+
                              |
        +---------------------+----------------------+
        |                     |                      |
        ▼                     ▼                      ▼
 PostgreSQL             Image Storage          AI Processing
  Database             (Cloudinary/S3)       (Flux/IDM-VTON)
                                                  |
                                                  ▼
                                      Image Segmentation
                                                  |
                                                  ▼
                                      Garment Alignment
                                                  |
                                                  ▼
                                       Color Replacement
                                                  |
                                                  ▼
                                      Final AI Generated Image
                                                  |
                                                  ▼
                                          Return Image URL
                                                  |
                                                  ▼
                                          Next.js Frontend
                                                  |
                                                  ▼
                                           User Downloads
```

---

# DATA FLOW DIAGRAM (DFD)

## Level 0 (Context Diagram)

```
                 +----------------+
                 |     USER       |
                 +--------+-------+
                          |
      Upload Images / Select Color
                          |
                          ▼
            +----------------------------+
            | AI Virtual Try-On System   |
            +----------------------------+
                          |
            Generated Image / Download
                          |
                          ▼
                     +---------+
                     |  USER   |
                     +---------+
```

---

## DFD Level 1

```
                    +------------------+
                    |      User        |
                    +--------+---------+
                             |
      Model Image, Clothes Image, Color
                             |
                             ▼
                 +-------------------------+
                 | 1. Upload Module        |
                 +-----------+-------------+
                             |
                             ▼
                +---------------------------+
                | 2. Image Validation       |
                +-----------+---------------+
                             |
                  Valid Images
                             |
                             ▼
                +----------------------------+
                | 3. AI Processing Module    |
                +-----------+----------------+
                            |
       +--------------------+----------------------+
       |                    |                      |
       ▼                    ▼                      ▼
Body Detection      Garment Detection      Color Processing
       |                    |                      |
       +--------------------+----------------------+
                            |
                            ▼
                +---------------------------+
                | 4. Image Generation       |
                +------------+--------------+
                             |
                             ▼
                +---------------------------+
                | 5. Save Generated Image   |
                +------------+--------------+
                             |
                             ▼
                       Generated Image
                             |
                             ▼
                    +----------------+
                    |      User      |
                    +----------------+
```

---

# DFD Level 2 (AI Processing)

```
Uploaded Images
        |
        ▼
+--------------------+
| Image Preprocessing|
+---------+----------+
          |
          ▼
+--------------------+
| Human Detection    |
+---------+----------+
          |
          ▼
+--------------------+
| Clothing Detection |
+---------+----------+
          |
          ▼
+--------------------+
| Garment Alignment  |
+---------+----------+
          |
          ▼
+--------------------+
| Apply New Color    |
+---------+----------+
          |
          ▼
+--------------------+
| AI Image Rendering |
+---------+----------+
          |
          ▼
 Final Generated Image
```

---


