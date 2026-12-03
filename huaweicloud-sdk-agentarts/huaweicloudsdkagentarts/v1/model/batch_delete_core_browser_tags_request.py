# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchDeleteCoreBrowserTagsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'browser_id': 'str',
        'body': 'BatchDeleteCoreBrowserTagsRequestBody'
    }

    attribute_map = {
        'browser_id': 'browser_id',
        'body': 'body'
    }

    def __init__(self, browser_id=None, body=None):
        r"""BatchDeleteCoreBrowserTagsRequest

        The model defined in huaweicloud sdk

        :param browser_id: **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。
        :type browser_id: str
        :param body: Body of the BatchDeleteCoreBrowserTagsRequest
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserTagsRequestBody`
        """
        
        

        self._browser_id = None
        self._body = None
        self.discriminator = None

        self.browser_id = browser_id
        if body is not None:
            self.body = body

    @property
    def browser_id(self):
        r"""Gets the browser_id of this BatchDeleteCoreBrowserTagsRequest.

        **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。

        :return: The browser_id of this BatchDeleteCoreBrowserTagsRequest.
        :rtype: str
        """
        return self._browser_id

    @browser_id.setter
    def browser_id(self, browser_id):
        r"""Sets the browser_id of this BatchDeleteCoreBrowserTagsRequest.

        **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。

        :param browser_id: The browser_id of this BatchDeleteCoreBrowserTagsRequest.
        :type browser_id: str
        """
        self._browser_id = browser_id

    @property
    def body(self):
        r"""Gets the body of this BatchDeleteCoreBrowserTagsRequest.

        :return: The body of this BatchDeleteCoreBrowserTagsRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserTagsRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this BatchDeleteCoreBrowserTagsRequest.

        :param body: The body of this BatchDeleteCoreBrowserTagsRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserTagsRequestBody`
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
        if not isinstance(other, BatchDeleteCoreBrowserTagsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
