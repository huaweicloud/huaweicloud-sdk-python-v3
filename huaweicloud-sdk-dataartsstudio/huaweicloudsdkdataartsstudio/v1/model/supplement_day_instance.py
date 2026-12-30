# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SupplementDayInstance:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'int',
        'status': 'str',
        'task_id': 'int',
        'task_name': 'str',
        'plan_time': 'int',
        'submit_time': 'int',
        'start_time': 'int',
        'end_time': 'int',
        'error_job_count': 'int',
        'schedu_type': 'int',
        'version': 'int',
        'force_success': 'bool',
        'ignore_success': 'bool'
    }

    attribute_map = {
        'id': 'id',
        'status': 'status',
        'task_id': 'task_id',
        'task_name': 'task_name',
        'plan_time': 'plan_time',
        'submit_time': 'submit_time',
        'start_time': 'start_time',
        'end_time': 'end_time',
        'error_job_count': 'error_job_count',
        'schedu_type': 'schedu_type',
        'version': 'version',
        'force_success': 'force_success',
        'ignore_success': 'ignore_success'
    }

    def __init__(self, id=None, status=None, task_id=None, task_name=None, plan_time=None, submit_time=None, start_time=None, end_time=None, error_job_count=None, schedu_type=None, version=None, force_success=None, ignore_success=None):
        r"""SupplementDayInstance

        The model defined in huaweicloud sdk

        :param id: **参数解释**： 作业实例ID。 **取值范围**： 不涉及。
        :type id: int
        :param status: **参数解释**： 作业实例状态。 **取值范围**： - running：运行中 - success：运行成功 - fail：运行失败 - waiting：等待运行 - manual-stop：取消 - pause：暂停 - freeze：冻结 - running-exception：运行异常 - skip-by-depend：跳过
        :type status: str
        :param task_id: **参数解释**： 作业ID。 **取值范围**： 不涉及。
        :type task_id: int
        :param task_name: **参数解释**： 作业名称。 **取值范围**： 不涉及。
        :type task_name: str
        :param plan_time: **参数解释**： 作业实例计划执行时间，13位毫秒时间戳。 **取值范围**： 13位毫秒时间戳。
        :type plan_time: int
        :param submit_time: **参数解释**： 作业实例提交时间，13位毫秒时间戳。 **取值范围**： 13位毫秒时间戳。
        :type submit_time: int
        :param start_time: **参数解释**： 作业实例实际执行开始时间，13位毫秒时间戳。未开始时不返回该字段。 **取值范围**： 13位毫秒时间戳。
        :type start_time: int
        :param end_time: **参数解释**： 作业实例实际执行结束时间，13位毫秒时间戳。未结束时该键不返回。 **取值范围**： 13位毫秒时间戳。
        :type end_time: int
        :param error_job_count: **参数解释**： 失败节点数。 **取值范围**： 大于等于0的整数。
        :type error_job_count: int
        :param schedu_type: **参数解释**： 调度类型。 **取值范围**： 5表示补数据调度。
        :type schedu_type: int
        :param version: **参数解释**： 作业实例版本。 **取值范围**： 不涉及。
        :type version: int
        :param force_success: **参数解释**： 作业实例是否为强制成功。 **取值范围**： true、false。
        :type force_success: bool
        :param ignore_success: **参数解释**： 作业实例是否为忽略失败成功。 **取值范围**： true、false。
        :type ignore_success: bool
        """
        
        

        self._id = None
        self._status = None
        self._task_id = None
        self._task_name = None
        self._plan_time = None
        self._submit_time = None
        self._start_time = None
        self._end_time = None
        self._error_job_count = None
        self._schedu_type = None
        self._version = None
        self._force_success = None
        self._ignore_success = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if status is not None:
            self.status = status
        if task_id is not None:
            self.task_id = task_id
        if task_name is not None:
            self.task_name = task_name
        if plan_time is not None:
            self.plan_time = plan_time
        if submit_time is not None:
            self.submit_time = submit_time
        if start_time is not None:
            self.start_time = start_time
        if end_time is not None:
            self.end_time = end_time
        if error_job_count is not None:
            self.error_job_count = error_job_count
        if schedu_type is not None:
            self.schedu_type = schedu_type
        if version is not None:
            self.version = version
        if force_success is not None:
            self.force_success = force_success
        if ignore_success is not None:
            self.ignore_success = ignore_success

    @property
    def id(self):
        r"""Gets the id of this SupplementDayInstance.

        **参数解释**： 作业实例ID。 **取值范围**： 不涉及。

        :return: The id of this SupplementDayInstance.
        :rtype: int
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this SupplementDayInstance.

        **参数解释**： 作业实例ID。 **取值范围**： 不涉及。

        :param id: The id of this SupplementDayInstance.
        :type id: int
        """
        self._id = id

    @property
    def status(self):
        r"""Gets the status of this SupplementDayInstance.

        **参数解释**： 作业实例状态。 **取值范围**： - running：运行中 - success：运行成功 - fail：运行失败 - waiting：等待运行 - manual-stop：取消 - pause：暂停 - freeze：冻结 - running-exception：运行异常 - skip-by-depend：跳过

        :return: The status of this SupplementDayInstance.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this SupplementDayInstance.

        **参数解释**： 作业实例状态。 **取值范围**： - running：运行中 - success：运行成功 - fail：运行失败 - waiting：等待运行 - manual-stop：取消 - pause：暂停 - freeze：冻结 - running-exception：运行异常 - skip-by-depend：跳过

        :param status: The status of this SupplementDayInstance.
        :type status: str
        """
        self._status = status

    @property
    def task_id(self):
        r"""Gets the task_id of this SupplementDayInstance.

        **参数解释**： 作业ID。 **取值范围**： 不涉及。

        :return: The task_id of this SupplementDayInstance.
        :rtype: int
        """
        return self._task_id

    @task_id.setter
    def task_id(self, task_id):
        r"""Sets the task_id of this SupplementDayInstance.

        **参数解释**： 作业ID。 **取值范围**： 不涉及。

        :param task_id: The task_id of this SupplementDayInstance.
        :type task_id: int
        """
        self._task_id = task_id

    @property
    def task_name(self):
        r"""Gets the task_name of this SupplementDayInstance.

        **参数解释**： 作业名称。 **取值范围**： 不涉及。

        :return: The task_name of this SupplementDayInstance.
        :rtype: str
        """
        return self._task_name

    @task_name.setter
    def task_name(self, task_name):
        r"""Sets the task_name of this SupplementDayInstance.

        **参数解释**： 作业名称。 **取值范围**： 不涉及。

        :param task_name: The task_name of this SupplementDayInstance.
        :type task_name: str
        """
        self._task_name = task_name

    @property
    def plan_time(self):
        r"""Gets the plan_time of this SupplementDayInstance.

        **参数解释**： 作业实例计划执行时间，13位毫秒时间戳。 **取值范围**： 13位毫秒时间戳。

        :return: The plan_time of this SupplementDayInstance.
        :rtype: int
        """
        return self._plan_time

    @plan_time.setter
    def plan_time(self, plan_time):
        r"""Sets the plan_time of this SupplementDayInstance.

        **参数解释**： 作业实例计划执行时间，13位毫秒时间戳。 **取值范围**： 13位毫秒时间戳。

        :param plan_time: The plan_time of this SupplementDayInstance.
        :type plan_time: int
        """
        self._plan_time = plan_time

    @property
    def submit_time(self):
        r"""Gets the submit_time of this SupplementDayInstance.

        **参数解释**： 作业实例提交时间，13位毫秒时间戳。 **取值范围**： 13位毫秒时间戳。

        :return: The submit_time of this SupplementDayInstance.
        :rtype: int
        """
        return self._submit_time

    @submit_time.setter
    def submit_time(self, submit_time):
        r"""Sets the submit_time of this SupplementDayInstance.

        **参数解释**： 作业实例提交时间，13位毫秒时间戳。 **取值范围**： 13位毫秒时间戳。

        :param submit_time: The submit_time of this SupplementDayInstance.
        :type submit_time: int
        """
        self._submit_time = submit_time

    @property
    def start_time(self):
        r"""Gets the start_time of this SupplementDayInstance.

        **参数解释**： 作业实例实际执行开始时间，13位毫秒时间戳。未开始时不返回该字段。 **取值范围**： 13位毫秒时间戳。

        :return: The start_time of this SupplementDayInstance.
        :rtype: int
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this SupplementDayInstance.

        **参数解释**： 作业实例实际执行开始时间，13位毫秒时间戳。未开始时不返回该字段。 **取值范围**： 13位毫秒时间戳。

        :param start_time: The start_time of this SupplementDayInstance.
        :type start_time: int
        """
        self._start_time = start_time

    @property
    def end_time(self):
        r"""Gets the end_time of this SupplementDayInstance.

        **参数解释**： 作业实例实际执行结束时间，13位毫秒时间戳。未结束时该键不返回。 **取值范围**： 13位毫秒时间戳。

        :return: The end_time of this SupplementDayInstance.
        :rtype: int
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this SupplementDayInstance.

        **参数解释**： 作业实例实际执行结束时间，13位毫秒时间戳。未结束时该键不返回。 **取值范围**： 13位毫秒时间戳。

        :param end_time: The end_time of this SupplementDayInstance.
        :type end_time: int
        """
        self._end_time = end_time

    @property
    def error_job_count(self):
        r"""Gets the error_job_count of this SupplementDayInstance.

        **参数解释**： 失败节点数。 **取值范围**： 大于等于0的整数。

        :return: The error_job_count of this SupplementDayInstance.
        :rtype: int
        """
        return self._error_job_count

    @error_job_count.setter
    def error_job_count(self, error_job_count):
        r"""Sets the error_job_count of this SupplementDayInstance.

        **参数解释**： 失败节点数。 **取值范围**： 大于等于0的整数。

        :param error_job_count: The error_job_count of this SupplementDayInstance.
        :type error_job_count: int
        """
        self._error_job_count = error_job_count

    @property
    def schedu_type(self):
        r"""Gets the schedu_type of this SupplementDayInstance.

        **参数解释**： 调度类型。 **取值范围**： 5表示补数据调度。

        :return: The schedu_type of this SupplementDayInstance.
        :rtype: int
        """
        return self._schedu_type

    @schedu_type.setter
    def schedu_type(self, schedu_type):
        r"""Sets the schedu_type of this SupplementDayInstance.

        **参数解释**： 调度类型。 **取值范围**： 5表示补数据调度。

        :param schedu_type: The schedu_type of this SupplementDayInstance.
        :type schedu_type: int
        """
        self._schedu_type = schedu_type

    @property
    def version(self):
        r"""Gets the version of this SupplementDayInstance.

        **参数解释**： 作业实例版本。 **取值范围**： 不涉及。

        :return: The version of this SupplementDayInstance.
        :rtype: int
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this SupplementDayInstance.

        **参数解释**： 作业实例版本。 **取值范围**： 不涉及。

        :param version: The version of this SupplementDayInstance.
        :type version: int
        """
        self._version = version

    @property
    def force_success(self):
        r"""Gets the force_success of this SupplementDayInstance.

        **参数解释**： 作业实例是否为强制成功。 **取值范围**： true、false。

        :return: The force_success of this SupplementDayInstance.
        :rtype: bool
        """
        return self._force_success

    @force_success.setter
    def force_success(self, force_success):
        r"""Sets the force_success of this SupplementDayInstance.

        **参数解释**： 作业实例是否为强制成功。 **取值范围**： true、false。

        :param force_success: The force_success of this SupplementDayInstance.
        :type force_success: bool
        """
        self._force_success = force_success

    @property
    def ignore_success(self):
        r"""Gets the ignore_success of this SupplementDayInstance.

        **参数解释**： 作业实例是否为忽略失败成功。 **取值范围**： true、false。

        :return: The ignore_success of this SupplementDayInstance.
        :rtype: bool
        """
        return self._ignore_success

    @ignore_success.setter
    def ignore_success(self, ignore_success):
        r"""Sets the ignore_success of this SupplementDayInstance.

        **参数解释**： 作业实例是否为忽略失败成功。 **取值范围**： true、false。

        :param ignore_success: The ignore_success of this SupplementDayInstance.
        :type ignore_success: bool
        """
        self._ignore_success = ignore_success

    def to_dict(self):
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
        if not isinstance(other, SupplementDayInstance):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
