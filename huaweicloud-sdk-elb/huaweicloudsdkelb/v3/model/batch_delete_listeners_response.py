# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchDeleteListenersResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'job_id': 'str',
        'listener_ids': 'list[str]'
    }

    attribute_map = {
        'job_id': 'job_id',
        'listener_ids': 'listener_ids'
    }

    def __init__(self, job_id=None, listener_ids=None):
        r"""BatchDeleteListenersResponse

        The model defined in huaweicloud sdk

        :param job_id: **参数解释**： 批量删除任务ID。  **取值范围**： 不涉及。
        :type job_id: str
        :param listener_ids: **参数解释**： 待删除的监听器ID列表。  **取值范围**： 不涉及。
        :type listener_ids: list[str]
        """
        
        super().__init__()

        self._job_id = None
        self._listener_ids = None
        self.discriminator = None

        if job_id is not None:
            self.job_id = job_id
        if listener_ids is not None:
            self.listener_ids = listener_ids

    @property
    def job_id(self):
        r"""Gets the job_id of this BatchDeleteListenersResponse.

        **参数解释**： 批量删除任务ID。  **取值范围**： 不涉及。

        :return: The job_id of this BatchDeleteListenersResponse.
        :rtype: str
        """
        return self._job_id

    @job_id.setter
    def job_id(self, job_id):
        r"""Sets the job_id of this BatchDeleteListenersResponse.

        **参数解释**： 批量删除任务ID。  **取值范围**： 不涉及。

        :param job_id: The job_id of this BatchDeleteListenersResponse.
        :type job_id: str
        """
        self._job_id = job_id

    @property
    def listener_ids(self):
        r"""Gets the listener_ids of this BatchDeleteListenersResponse.

        **参数解释**： 待删除的监听器ID列表。  **取值范围**： 不涉及。

        :return: The listener_ids of this BatchDeleteListenersResponse.
        :rtype: list[str]
        """
        return self._listener_ids

    @listener_ids.setter
    def listener_ids(self, listener_ids):
        r"""Sets the listener_ids of this BatchDeleteListenersResponse.

        **参数解释**： 待删除的监听器ID列表。  **取值范围**： 不涉及。

        :param listener_ids: The listener_ids of this BatchDeleteListenersResponse.
        :type listener_ids: list[str]
        """
        self._listener_ids = listener_ids

    def to_dict(self):
        import warnings
        warnings.warn("BatchDeleteListenersResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, BatchDeleteListenersResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
