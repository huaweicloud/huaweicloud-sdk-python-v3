# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchDeleteCoreBrowserProfileTagsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'x_hw_agentarts_browser_profile_id': 'str',
        'body': 'BatchDeleteCoreBrowserProfileTagsRequestBody'
    }

    attribute_map = {
        'x_hw_agentarts_browser_profile_id': 'X-Hw-Agentarts-Browser-Profile-Id',
        'body': 'body'
    }

    def __init__(self, x_hw_agentarts_browser_profile_id=None, body=None):
        r"""BatchDeleteCoreBrowserProfileTagsRequest

        The model defined in huaweicloud sdk

        :param x_hw_agentarts_browser_profile_id: **参数解释：** 浏览器 Profile 的唯一标识符。由控制面创建并返回。 **约束限制：** 长度范围：1到128个字符。 **取值范围：** 长度1到128个字符。 **默认取值：** 不涉及。
        :type x_hw_agentarts_browser_profile_id: str
        :param body: Body of the BatchDeleteCoreBrowserProfileTagsRequest
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserProfileTagsRequestBody`
        """
        
        

        self._x_hw_agentarts_browser_profile_id = None
        self._body = None
        self.discriminator = None

        self.x_hw_agentarts_browser_profile_id = x_hw_agentarts_browser_profile_id
        if body is not None:
            self.body = body

    @property
    def x_hw_agentarts_browser_profile_id(self):
        r"""Gets the x_hw_agentarts_browser_profile_id of this BatchDeleteCoreBrowserProfileTagsRequest.

        **参数解释：** 浏览器 Profile 的唯一标识符。由控制面创建并返回。 **约束限制：** 长度范围：1到128个字符。 **取值范围：** 长度1到128个字符。 **默认取值：** 不涉及。

        :return: The x_hw_agentarts_browser_profile_id of this BatchDeleteCoreBrowserProfileTagsRequest.
        :rtype: str
        """
        return self._x_hw_agentarts_browser_profile_id

    @x_hw_agentarts_browser_profile_id.setter
    def x_hw_agentarts_browser_profile_id(self, x_hw_agentarts_browser_profile_id):
        r"""Sets the x_hw_agentarts_browser_profile_id of this BatchDeleteCoreBrowserProfileTagsRequest.

        **参数解释：** 浏览器 Profile 的唯一标识符。由控制面创建并返回。 **约束限制：** 长度范围：1到128个字符。 **取值范围：** 长度1到128个字符。 **默认取值：** 不涉及。

        :param x_hw_agentarts_browser_profile_id: The x_hw_agentarts_browser_profile_id of this BatchDeleteCoreBrowserProfileTagsRequest.
        :type x_hw_agentarts_browser_profile_id: str
        """
        self._x_hw_agentarts_browser_profile_id = x_hw_agentarts_browser_profile_id

    @property
    def body(self):
        r"""Gets the body of this BatchDeleteCoreBrowserProfileTagsRequest.

        :return: The body of this BatchDeleteCoreBrowserProfileTagsRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserProfileTagsRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this BatchDeleteCoreBrowserProfileTagsRequest.

        :param body: The body of this BatchDeleteCoreBrowserProfileTagsRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserProfileTagsRequestBody`
        """
        self._body = body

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
        if not isinstance(other, BatchDeleteCoreBrowserProfileTagsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
