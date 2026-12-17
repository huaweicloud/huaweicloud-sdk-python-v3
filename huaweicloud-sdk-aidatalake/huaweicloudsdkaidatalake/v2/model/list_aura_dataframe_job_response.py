# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListAuraDataframeJobResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'job_list': 'list[ShowDataframeJobResp]',
        'total': 'int',
        'x_request_id': 'str'
    }

    attribute_map = {
        'job_list': 'job_list',
        'total': 'total',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, job_list=None, total=None, x_request_id=None):
        r"""ListAuraDataframeJobResponse

        The model defined in huaweicloud sdk

        :param job_list: **参数解释**：作业响应列表。 **约束限制**：不涉及。 **取值范围**：不涉及 **默认取值**：不涉及。
        :type job_list: list[:class:`huaweicloudsdkaidatalake.v2.ShowDataframeJobResp`]
        :param total: **参数解释**：作业总数。 **约束限制**：不涉及。 **取值范围**：不涉及 **默认取值**：不涉及。
        :type total: int
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._job_list = None
        self._total = None
        self._x_request_id = None
        self.discriminator = None

        if job_list is not None:
            self.job_list = job_list
        if total is not None:
            self.total = total
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def job_list(self):
        r"""Gets the job_list of this ListAuraDataframeJobResponse.

        **参数解释**：作业响应列表。 **约束限制**：不涉及。 **取值范围**：不涉及 **默认取值**：不涉及。

        :return: The job_list of this ListAuraDataframeJobResponse.
        :rtype: list[:class:`huaweicloudsdkaidatalake.v2.ShowDataframeJobResp`]
        """
        return self._job_list

    @job_list.setter
    def job_list(self, job_list):
        r"""Sets the job_list of this ListAuraDataframeJobResponse.

        **参数解释**：作业响应列表。 **约束限制**：不涉及。 **取值范围**：不涉及 **默认取值**：不涉及。

        :param job_list: The job_list of this ListAuraDataframeJobResponse.
        :type job_list: list[:class:`huaweicloudsdkaidatalake.v2.ShowDataframeJobResp`]
        """
        self._job_list = job_list

    @property
    def total(self):
        r"""Gets the total of this ListAuraDataframeJobResponse.

        **参数解释**：作业总数。 **约束限制**：不涉及。 **取值范围**：不涉及 **默认取值**：不涉及。

        :return: The total of this ListAuraDataframeJobResponse.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this ListAuraDataframeJobResponse.

        **参数解释**：作业总数。 **约束限制**：不涉及。 **取值范围**：不涉及 **默认取值**：不涉及。

        :param total: The total of this ListAuraDataframeJobResponse.
        :type total: int
        """
        self._total = total

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ListAuraDataframeJobResponse.

        :return: The x_request_id of this ListAuraDataframeJobResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ListAuraDataframeJobResponse.

        :param x_request_id: The x_request_id of this ListAuraDataframeJobResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ListAuraDataframeJobResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListAuraDataframeJobResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
