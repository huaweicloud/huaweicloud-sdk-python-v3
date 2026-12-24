# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentProjectTaskSubtaskProgress:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'total': 'int',
        'running': 'int',
        'completed': 'int',
        'failed': 'int',
        'stopped': 'int'
    }

    attribute_map = {
        'total': 'total',
        'running': 'running',
        'completed': 'completed',
        'failed': 'failed',
        'stopped': 'stopped'
    }

    def __init__(self, total=None, running=None, completed=None, failed=None, stopped=None):
        r"""CoreAgentProjectTaskSubtaskProgress

        The model defined in huaweicloud sdk

        :param total: 子任务总数（含所有状态）。
        :type total: int
        :param running: 运行中子任务数（status&#x3D;RUNNING）。
        :type running: int
        :param completed: 已完成子任务数（status&#x3D;COMPLETED）。
        :type completed: int
        :param failed: 失败子任务数（status&#x3D;FAILED）。
        :type failed: int
        :param stopped: 已停止/已取消子任务数（status&#x3D;STOPPED）。
        :type stopped: int
        """
        
        

        self._total = None
        self._running = None
        self._completed = None
        self._failed = None
        self._stopped = None
        self.discriminator = None

        self.total = total
        self.running = running
        self.completed = completed
        self.failed = failed
        self.stopped = stopped

    @property
    def total(self):
        r"""Gets the total of this CoreAgentProjectTaskSubtaskProgress.

        子任务总数（含所有状态）。

        :return: The total of this CoreAgentProjectTaskSubtaskProgress.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this CoreAgentProjectTaskSubtaskProgress.

        子任务总数（含所有状态）。

        :param total: The total of this CoreAgentProjectTaskSubtaskProgress.
        :type total: int
        """
        self._total = total

    @property
    def running(self):
        r"""Gets the running of this CoreAgentProjectTaskSubtaskProgress.

        运行中子任务数（status=RUNNING）。

        :return: The running of this CoreAgentProjectTaskSubtaskProgress.
        :rtype: int
        """
        return self._running

    @running.setter
    def running(self, running):
        r"""Sets the running of this CoreAgentProjectTaskSubtaskProgress.

        运行中子任务数（status=RUNNING）。

        :param running: The running of this CoreAgentProjectTaskSubtaskProgress.
        :type running: int
        """
        self._running = running

    @property
    def completed(self):
        r"""Gets the completed of this CoreAgentProjectTaskSubtaskProgress.

        已完成子任务数（status=COMPLETED）。

        :return: The completed of this CoreAgentProjectTaskSubtaskProgress.
        :rtype: int
        """
        return self._completed

    @completed.setter
    def completed(self, completed):
        r"""Sets the completed of this CoreAgentProjectTaskSubtaskProgress.

        已完成子任务数（status=COMPLETED）。

        :param completed: The completed of this CoreAgentProjectTaskSubtaskProgress.
        :type completed: int
        """
        self._completed = completed

    @property
    def failed(self):
        r"""Gets the failed of this CoreAgentProjectTaskSubtaskProgress.

        失败子任务数（status=FAILED）。

        :return: The failed of this CoreAgentProjectTaskSubtaskProgress.
        :rtype: int
        """
        return self._failed

    @failed.setter
    def failed(self, failed):
        r"""Sets the failed of this CoreAgentProjectTaskSubtaskProgress.

        失败子任务数（status=FAILED）。

        :param failed: The failed of this CoreAgentProjectTaskSubtaskProgress.
        :type failed: int
        """
        self._failed = failed

    @property
    def stopped(self):
        r"""Gets the stopped of this CoreAgentProjectTaskSubtaskProgress.

        已停止/已取消子任务数（status=STOPPED）。

        :return: The stopped of this CoreAgentProjectTaskSubtaskProgress.
        :rtype: int
        """
        return self._stopped

    @stopped.setter
    def stopped(self, stopped):
        r"""Sets the stopped of this CoreAgentProjectTaskSubtaskProgress.

        已停止/已取消子任务数（status=STOPPED）。

        :param stopped: The stopped of this CoreAgentProjectTaskSubtaskProgress.
        :type stopped: int
        """
        self._stopped = stopped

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
        if not isinstance(other, CoreAgentProjectTaskSubtaskProgress):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
