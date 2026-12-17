# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowBackupRestoreTaskResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'task_id': 'str',
        'task_type': 'str',
        'task_status': 'str',
        'task_progress': 'str',
        'target_cluster_id': 'str',
        'target_cluster_name': 'str',
        'backup_id': 'str',
        'backup_name': 'str',
        'backup_job_id': 'str',
        'error_msg': 'str',
        'start_time': 'str',
        'end_time': 'str',
        'metadata': 'list[BackupDatabaseMapping]',
        'x_request_id': 'str'
    }

    attribute_map = {
        'task_id': 'task_id',
        'task_type': 'task_type',
        'task_status': 'task_status',
        'task_progress': 'task_progress',
        'target_cluster_id': 'target_cluster_id',
        'target_cluster_name': 'target_cluster_name',
        'backup_id': 'backup_id',
        'backup_name': 'backup_name',
        'backup_job_id': 'backup_job_id',
        'error_msg': 'error_msg',
        'start_time': 'start_time',
        'end_time': 'end_time',
        'metadata': 'metadata',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, task_id=None, task_type=None, task_status=None, task_progress=None, target_cluster_id=None, target_cluster_name=None, backup_id=None, backup_name=None, backup_job_id=None, error_msg=None, start_time=None, end_time=None, metadata=None, x_request_id=None):
        r"""ShowBackupRestoreTaskResponse

        The model defined in huaweicloud sdk

        :param task_id: **参数解释**：备份或恢复任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type task_id: str
        :param task_type: **参数解释**：任务类型。 **约束限制**：不涉及。 **取值范围**：BACKUP（备份）、RESTORE（恢复）。 **默认取值**：不涉及。
        :type task_type: str
        :param task_status: **参数解释**：任务状态。 **约束限制**：不涉及。 **取值范围**：RUNNING（执行中）、FAILED（失败）、STOPPED（已取消）、SUCCESS（成功）。 **默认取值**：提交任务时写入 RUNNING。
        :type task_status: str
        :param task_progress: **参数解释**：任务进度。 **约束限制**：不涉及。 **取值范围**：0%-100% 形式的百分比字符串。 **默认取值**：不涉及。
        :type task_progress: str
        :param target_cluster_id: **参数解释**：目标集群ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type target_cluster_id: str
        :param target_cluster_name: **参数解释**：目标集群名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type target_cluster_name: str
        :param backup_id: **参数解释**：备份ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type backup_id: str
        :param backup_name: **参数解释**：备份名称。 **约束限制**：不涉及。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。
        :type backup_name: str
        :param backup_job_id: **参数解释**：备份任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type backup_job_id: str
        :param error_msg: **参数解释**：任务失败原因。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及。
        :type error_msg: str
        :param start_time: **参数解释**：任务开始时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及。
        :type start_time: str
        :param end_time: **参数解释**：任务结束时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及，任务未结束时不返回。
        :type end_time: str
        :param metadata: **参数解释**：任务携带的库表映射元数据。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，metadata 为空时返回空数组。
        :type metadata: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseMapping`]
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._task_id = None
        self._task_type = None
        self._task_status = None
        self._task_progress = None
        self._target_cluster_id = None
        self._target_cluster_name = None
        self._backup_id = None
        self._backup_name = None
        self._backup_job_id = None
        self._error_msg = None
        self._start_time = None
        self._end_time = None
        self._metadata = None
        self._x_request_id = None
        self.discriminator = None

        self.task_id = task_id
        self.task_type = task_type
        self.task_status = task_status
        if task_progress is not None:
            self.task_progress = task_progress
        if target_cluster_id is not None:
            self.target_cluster_id = target_cluster_id
        if target_cluster_name is not None:
            self.target_cluster_name = target_cluster_name
        if backup_id is not None:
            self.backup_id = backup_id
        if backup_name is not None:
            self.backup_name = backup_name
        if backup_job_id is not None:
            self.backup_job_id = backup_job_id
        if error_msg is not None:
            self.error_msg = error_msg
        self.start_time = start_time
        if end_time is not None:
            self.end_time = end_time
        if metadata is not None:
            self.metadata = metadata
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def task_id(self):
        r"""Gets the task_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份或恢复任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The task_id of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._task_id

    @task_id.setter
    def task_id(self, task_id):
        r"""Sets the task_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份或恢复任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param task_id: The task_id of this ShowBackupRestoreTaskResponse.
        :type task_id: str
        """
        self._task_id = task_id

    @property
    def task_type(self):
        r"""Gets the task_type of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务类型。 **约束限制**：不涉及。 **取值范围**：BACKUP（备份）、RESTORE（恢复）。 **默认取值**：不涉及。

        :return: The task_type of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._task_type

    @task_type.setter
    def task_type(self, task_type):
        r"""Sets the task_type of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务类型。 **约束限制**：不涉及。 **取值范围**：BACKUP（备份）、RESTORE（恢复）。 **默认取值**：不涉及。

        :param task_type: The task_type of this ShowBackupRestoreTaskResponse.
        :type task_type: str
        """
        self._task_type = task_type

    @property
    def task_status(self):
        r"""Gets the task_status of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务状态。 **约束限制**：不涉及。 **取值范围**：RUNNING（执行中）、FAILED（失败）、STOPPED（已取消）、SUCCESS（成功）。 **默认取值**：提交任务时写入 RUNNING。

        :return: The task_status of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._task_status

    @task_status.setter
    def task_status(self, task_status):
        r"""Sets the task_status of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务状态。 **约束限制**：不涉及。 **取值范围**：RUNNING（执行中）、FAILED（失败）、STOPPED（已取消）、SUCCESS（成功）。 **默认取值**：提交任务时写入 RUNNING。

        :param task_status: The task_status of this ShowBackupRestoreTaskResponse.
        :type task_status: str
        """
        self._task_status = task_status

    @property
    def task_progress(self):
        r"""Gets the task_progress of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务进度。 **约束限制**：不涉及。 **取值范围**：0%-100% 形式的百分比字符串。 **默认取值**：不涉及。

        :return: The task_progress of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._task_progress

    @task_progress.setter
    def task_progress(self, task_progress):
        r"""Sets the task_progress of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务进度。 **约束限制**：不涉及。 **取值范围**：0%-100% 形式的百分比字符串。 **默认取值**：不涉及。

        :param task_progress: The task_progress of this ShowBackupRestoreTaskResponse.
        :type task_progress: str
        """
        self._task_progress = task_progress

    @property
    def target_cluster_id(self):
        r"""Gets the target_cluster_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：目标集群ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The target_cluster_id of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._target_cluster_id

    @target_cluster_id.setter
    def target_cluster_id(self, target_cluster_id):
        r"""Sets the target_cluster_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：目标集群ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param target_cluster_id: The target_cluster_id of this ShowBackupRestoreTaskResponse.
        :type target_cluster_id: str
        """
        self._target_cluster_id = target_cluster_id

    @property
    def target_cluster_name(self):
        r"""Gets the target_cluster_name of this ShowBackupRestoreTaskResponse.

        **参数解释**：目标集群名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The target_cluster_name of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._target_cluster_name

    @target_cluster_name.setter
    def target_cluster_name(self, target_cluster_name):
        r"""Sets the target_cluster_name of this ShowBackupRestoreTaskResponse.

        **参数解释**：目标集群名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param target_cluster_name: The target_cluster_name of this ShowBackupRestoreTaskResponse.
        :type target_cluster_name: str
        """
        self._target_cluster_name = target_cluster_name

    @property
    def backup_id(self):
        r"""Gets the backup_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The backup_id of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._backup_id

    @backup_id.setter
    def backup_id(self, backup_id):
        r"""Sets the backup_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param backup_id: The backup_id of this ShowBackupRestoreTaskResponse.
        :type backup_id: str
        """
        self._backup_id = backup_id

    @property
    def backup_name(self):
        r"""Gets the backup_name of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份名称。 **约束限制**：不涉及。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。

        :return: The backup_name of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._backup_name

    @backup_name.setter
    def backup_name(self, backup_name):
        r"""Sets the backup_name of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份名称。 **约束限制**：不涉及。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。

        :param backup_name: The backup_name of this ShowBackupRestoreTaskResponse.
        :type backup_name: str
        """
        self._backup_name = backup_name

    @property
    def backup_job_id(self):
        r"""Gets the backup_job_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The backup_job_id of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._backup_job_id

    @backup_job_id.setter
    def backup_job_id(self, backup_job_id):
        r"""Sets the backup_job_id of this ShowBackupRestoreTaskResponse.

        **参数解释**：备份任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param backup_job_id: The backup_job_id of this ShowBackupRestoreTaskResponse.
        :type backup_job_id: str
        """
        self._backup_job_id = backup_job_id

    @property
    def error_msg(self):
        r"""Gets the error_msg of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务失败原因。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及。

        :return: The error_msg of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._error_msg

    @error_msg.setter
    def error_msg(self, error_msg):
        r"""Sets the error_msg of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务失败原因。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及。

        :param error_msg: The error_msg of this ShowBackupRestoreTaskResponse.
        :type error_msg: str
        """
        self._error_msg = error_msg

    @property
    def start_time(self):
        r"""Gets the start_time of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务开始时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及。

        :return: The start_time of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务开始时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及。

        :param start_time: The start_time of this ShowBackupRestoreTaskResponse.
        :type start_time: str
        """
        self._start_time = start_time

    @property
    def end_time(self):
        r"""Gets the end_time of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务结束时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及，任务未结束时不返回。

        :return: The end_time of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务结束时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及，任务未结束时不返回。

        :param end_time: The end_time of this ShowBackupRestoreTaskResponse.
        :type end_time: str
        """
        self._end_time = end_time

    @property
    def metadata(self):
        r"""Gets the metadata of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务携带的库表映射元数据。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，metadata 为空时返回空数组。

        :return: The metadata of this ShowBackupRestoreTaskResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseMapping`]
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this ShowBackupRestoreTaskResponse.

        **参数解释**：任务携带的库表映射元数据。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，metadata 为空时返回空数组。

        :param metadata: The metadata of this ShowBackupRestoreTaskResponse.
        :type metadata: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseMapping`]
        """
        self._metadata = metadata

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ShowBackupRestoreTaskResponse.

        :return: The x_request_id of this ShowBackupRestoreTaskResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ShowBackupRestoreTaskResponse.

        :param x_request_id: The x_request_id of this ShowBackupRestoreTaskResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ShowBackupRestoreTaskResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ShowBackupRestoreTaskResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
