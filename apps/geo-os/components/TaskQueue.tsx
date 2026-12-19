import { ClipboardList } from "lucide-react";
import type { PendingTask } from "@/lib/tasks";

export function TaskQueue({ tasks }: { tasks: PendingTask[] }) {
  return (
    <section className="panel task-panel" id="tasks">
      <div className="section-head">
        <div>
          <p className="eyebrow">Codex Queue</p>
          <h2>งานที่รอให้ Codex ทำ</h2>
        </div>
        <span className="count-pill">{tasks.length} pending</span>
      </div>

      <div className="task-list">
        {tasks.length === 0 ? (
          <div className="empty-state">
            <ClipboardList size={22} aria-hidden="true" />
            <p>ยังไม่มี pending task กด Queue task จาก workflow ด้านบนได้เลย</p>
          </div>
        ) : (
          tasks.map((task) => (
            <article className="task-row" key={task.path}>
              <ClipboardList size={17} aria-hidden="true" />
              <div>
                <h3>{task.name}</h3>
                <p>{task.path}</p>
              </div>
            </article>
          ))
        )}
      </div>
    </section>
  );
}
