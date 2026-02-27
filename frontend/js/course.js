async function loadCourses() {
    const courseList = document.getElementById('course-list');
    if (!courseList) return;

    try {
        const response = await apiRequest('courses/', 'GET', null, false);
        const courses = response.results || response;

        courseList.innerHTML = courses.map(course => `
            <div class="card">
                <div class="card-img"></div>
                <div class="card-content">
                    <h3>${course.title}</h3>
                    <p>${course.instructor_name} • ${course.category_name}</p>
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 700; color: var(--primary);">$${course.price}</span>
                        <a href="course-detail.html?id=${course.id}" class="btn btn-primary" style="padding: 0.4rem 0.8rem; font-size: 0.8rem;">View Details</a>
                    </div>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading courses:', error);
    }
}

async function loadCourseDetail() {
    const urlParams = new URLSearchParams(window.location.search);
    const id = urlParams.get('id');
    if (!id) return;

    try {
        const course = await apiRequest(`courses/${id}/`, 'GET', null, false);
        // Map elements and populate
        document.getElementById('course-title').innerText = course.title;
        document.getElementById('course-desc').innerText = course.description;
        document.getElementById('course-instructor').innerText = `Instructor: ${course.instructor_name}`;

        const modulesList = document.getElementById('modules-list');
        modulesList.innerHTML = course.modules.map(module => `
            <div style="margin-bottom: 1.5rem;">
                <h4>${module.title}</h4>
                <ul style="list-style: none; padding-left: 1rem; margin-top: 0.5rem;">
                    ${module.lectures.map(lecture => `
                        <li style="color: var(--text-muted); padding: 0.3rem 0; border-bottom: 1px solid var(--border);">
                            ${lecture.title} 
                            ${localStorage.getItem('access_token') ? `<a href="#" onclick="watchLecture(${lecture.id})" style="float: right; color: var(--primary); font-size: 0.8rem; text-decoration: none;">Watch</a>` : ''}
                        </li>
                    `).join('')}
                </ul>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading course detail:', error);
    }
}
