# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchApproveOrdersBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'ids': 'list[str]',
        'reason': 'str'
    }

    attribute_map = {
        'ids': 'ids',
        'reason': 'reason'
    }

    def __init__(self, ids=None, reason=None):
        r"""BatchApproveOrdersBody

        The model defined in huaweicloud sdk

        :param ids: 待批量通过的审批单ID列表。
        :type ids: list[str]
        :param reason: 第三方审批理由。
        :type reason: str
        """
        
        

        self._ids = None
        self._reason = None
        self.discriminator = None

        self.ids = ids
        if reason is not None:
            self.reason = reason

    @property
    def ids(self):
        r"""Gets the ids of this BatchApproveOrdersBody.

        待批量通过的审批单ID列表。

        :return: The ids of this BatchApproveOrdersBody.
        :rtype: list[str]
        """
        return self._ids

    @ids.setter
    def ids(self, ids):
        r"""Sets the ids of this BatchApproveOrdersBody.

        待批量通过的审批单ID列表。

        :param ids: The ids of this BatchApproveOrdersBody.
        :type ids: list[str]
        """
        self._ids = ids

    @property
    def reason(self):
        r"""Gets the reason of this BatchApproveOrdersBody.

        第三方审批理由。

        :return: The reason of this BatchApproveOrdersBody.
        :rtype: str
        """
        return self._reason

    @reason.setter
    def reason(self, reason):
        r"""Sets the reason of this BatchApproveOrdersBody.

        第三方审批理由。

        :param reason: The reason of this BatchApproveOrdersBody.
        :type reason: str
        """
        self._reason = reason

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
        if not isinstance(other, BatchApproveOrdersBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
