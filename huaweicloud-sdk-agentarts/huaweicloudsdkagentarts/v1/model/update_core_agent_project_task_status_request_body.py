# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreAgentProjectTaskStatusRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'status': 'str',
        'abnormal_reason': 'str',
        'subtasks': 'list[CoreAgentProjectTaskSubtask]'
    }

    attribute_map = {
        'status': 'status',
        'abnormal_reason': 'abnormal_reason',
        'subtasks': 'subtasks'
    }

    def __init__(self, status=None, abnormal_reason=None, subtasks=None):
        r"""UpdateCoreAgentProjectTaskStatusRequestBody

        The model defined in huaweicloud sdk

        :param status: 任务状态。RUNNING 运行中；ABNORMAL 运行中异常；COMPLETED 已完成；FAILED 失败；STOPPED 已停止；RUNNING/ABNORMAL 为非终态。
        :type status: str
        :param abnormal_reason: 运行中异常原因。status&#x3D;ABNORMAL 时记录；null 或不传表示不修改，空字符串表示清空；status 离开 ABNORMAL 时服务端自动清空。
        :type abnormal_reason: str
        :param subtasks: 子任务列表全量快照。null 或不传表示不修改，空数组表示清空全部子任务，非空时整体覆盖已保存的子任务列表。数组顺序即展示顺序，建议主 Agent 保持稳定顺序（如创建顺序）。
        :type subtasks: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtask`]
        """
        
        

        self._status = None
        self._abnormal_reason = None
        self._subtasks = None
        self.discriminator = None

        self.status = status
        if abnormal_reason is not None:
            self.abnormal_reason = abnormal_reason
        if subtasks is not None:
            self.subtasks = subtasks

    @property
    def status(self):
        r"""Gets the status of this UpdateCoreAgentProjectTaskStatusRequestBody.

        任务状态。RUNNING 运行中；ABNORMAL 运行中异常；COMPLETED 已完成；FAILED 失败；STOPPED 已停止；RUNNING/ABNORMAL 为非终态。

        :return: The status of this UpdateCoreAgentProjectTaskStatusRequestBody.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this UpdateCoreAgentProjectTaskStatusRequestBody.

        任务状态。RUNNING 运行中；ABNORMAL 运行中异常；COMPLETED 已完成；FAILED 失败；STOPPED 已停止；RUNNING/ABNORMAL 为非终态。

        :param status: The status of this UpdateCoreAgentProjectTaskStatusRequestBody.
        :type status: str
        """
        self._status = status

    @property
    def abnormal_reason(self):
        r"""Gets the abnormal_reason of this UpdateCoreAgentProjectTaskStatusRequestBody.

        运行中异常原因。status=ABNORMAL 时记录；null 或不传表示不修改，空字符串表示清空；status 离开 ABNORMAL 时服务端自动清空。

        :return: The abnormal_reason of this UpdateCoreAgentProjectTaskStatusRequestBody.
        :rtype: str
        """
        return self._abnormal_reason

    @abnormal_reason.setter
    def abnormal_reason(self, abnormal_reason):
        r"""Sets the abnormal_reason of this UpdateCoreAgentProjectTaskStatusRequestBody.

        运行中异常原因。status=ABNORMAL 时记录；null 或不传表示不修改，空字符串表示清空；status 离开 ABNORMAL 时服务端自动清空。

        :param abnormal_reason: The abnormal_reason of this UpdateCoreAgentProjectTaskStatusRequestBody.
        :type abnormal_reason: str
        """
        self._abnormal_reason = abnormal_reason

    @property
    def subtasks(self):
        r"""Gets the subtasks of this UpdateCoreAgentProjectTaskStatusRequestBody.

        子任务列表全量快照。null 或不传表示不修改，空数组表示清空全部子任务，非空时整体覆盖已保存的子任务列表。数组顺序即展示顺序，建议主 Agent 保持稳定顺序（如创建顺序）。

        :return: The subtasks of this UpdateCoreAgentProjectTaskStatusRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtask`]
        """
        return self._subtasks

    @subtasks.setter
    def subtasks(self, subtasks):
        r"""Sets the subtasks of this UpdateCoreAgentProjectTaskStatusRequestBody.

        子任务列表全量快照。null 或不传表示不修改，空数组表示清空全部子任务，非空时整体覆盖已保存的子任务列表。数组顺序即展示顺序，建议主 Agent 保持稳定顺序（如创建顺序）。

        :param subtasks: The subtasks of this UpdateCoreAgentProjectTaskStatusRequestBody.
        :type subtasks: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentProjectTaskSubtask`]
        """
        self._subtasks = subtasks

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
        if not isinstance(other, UpdateCoreAgentProjectTaskStatusRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
