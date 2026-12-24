# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentProjectTaskSubtask:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'description': 'str',
        'status': 'str'
    }

    attribute_map = {
        'description': 'description',
        'status': 'status'
    }

    def __init__(self, description=None, status=None):
        r"""CoreAgentProjectTaskSubtask

        The model defined in huaweicloud sdk

        :param description: 子任务描述（主 Agent 拆分出的子任务目标）。
        :type description: str
        :param status: 子任务状态（A2A 映射后的统一枚举）。RUNNING 运行中（A2A submitted/working）；COMPLETED 已完成（completed）；FAILED 失败（failed/rejected）；STOPPED 已取消（canceled）；input-required/unknown 暂按 RUNNING 处理。
        :type status: str
        """
        
        

        self._description = None
        self._status = None
        self.discriminator = None

        self.description = description
        self.status = status

    @property
    def description(self):
        r"""Gets the description of this CoreAgentProjectTaskSubtask.

        子任务描述（主 Agent 拆分出的子任务目标）。

        :return: The description of this CoreAgentProjectTaskSubtask.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CoreAgentProjectTaskSubtask.

        子任务描述（主 Agent 拆分出的子任务目标）。

        :param description: The description of this CoreAgentProjectTaskSubtask.
        :type description: str
        """
        self._description = description

    @property
    def status(self):
        r"""Gets the status of this CoreAgentProjectTaskSubtask.

        子任务状态（A2A 映射后的统一枚举）。RUNNING 运行中（A2A submitted/working）；COMPLETED 已完成（completed）；FAILED 失败（failed/rejected）；STOPPED 已取消（canceled）；input-required/unknown 暂按 RUNNING 处理。

        :return: The status of this CoreAgentProjectTaskSubtask.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this CoreAgentProjectTaskSubtask.

        子任务状态（A2A 映射后的统一枚举）。RUNNING 运行中（A2A submitted/working）；COMPLETED 已完成（completed）；FAILED 失败（failed/rejected）；STOPPED 已取消（canceled）；input-required/unknown 暂按 RUNNING 处理。

        :param status: The status of this CoreAgentProjectTaskSubtask.
        :type status: str
        """
        self._status = status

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
        if not isinstance(other, CoreAgentProjectTaskSubtask):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
